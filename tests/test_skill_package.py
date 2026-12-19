"""Offline integrity checks for the shipped skill, using only Python's stdlib.

Set ENGINEERING_SKILL_ROOT to validate another copy of the bundle. These checks
verify package invariants; realistic agent exercises are documented separately.
"""

from collections import Counter
import hashlib
import html
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import subprocess
import tempfile
import unicodedata
import unittest
from urllib.parse import unquote, urlsplit


REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get(
    "ENGINEERING_SKILL_ROOT",
    str(REPO / "skills" / "software-engineering-build-standard"),
)).resolve()
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
IMPLICIT_YAML_TYPE = re.compile(r"""
    (?:~|null|true|false|y|n|yes|no|on|off)              # nulls and booleans
    | [-+]?(?:\.inf|\.nan|0x[\da-f_]+|0o[0-7_]+|0b[01_]+)
    | [-+]?(?:\d[\d_]*(?:\.[\d_]*)?|\.[\d_]+)(?:e[-+]?\d+)?
    | [-+]?\d[\d_]*(?::[0-5]?\d)+(?:\.[\d_]*)?         # YAML 1.1 base-60 numbers
    | \d{4}-\d{1,2}-\d{1,2}(?:[t \t]\d.*)?           # dates and timestamps
""", re.ASCII | re.IGNORECASE | re.VERBOSE)


def regular_files(root, skip_names=frozenset()):
    """Inventory regular files, refusing unsafe nodes before reading or descending.

    pathlib's recursive glob can descend into Windows junctions before yielding
    them. Check each node's lstat metadata first; never enumerate a linked folder.
    This is a static package check, not a defense against concurrent path changes.
    """
    metadata = root.lstat()
    if stat.S_ISLNK(metadata.st_mode):
        raise AssertionError("Source tree contains a symlink: {}".format(root))
    if getattr(metadata, "st_file_attributes", 0) & 0x400:
        raise AssertionError("Source tree contains a Windows reparse point: {}".format(root))
    if stat.S_ISREG(metadata.st_mode):
        yield root
    elif stat.S_ISDIR(metadata.st_mode):
        for child in sorted(root.iterdir(), key=lambda path: path.name):
            if child.name not in skip_names:
                yield from regular_files(child, skip_names)
    else:
        raise AssertionError("Source tree contains a nonregular node: {}".format(root))


def snapshot_paths(block):
    """Read top-level rows and their direct children; ignore explanatory wraps."""
    parent = None
    for line in block.splitlines():
        row = re.match(r"^(  |    )(\S+)", line)
        if row:
            indent, entry = row.groups()
            path = entry.rstrip(",/")
            if indent == "  ":
                parent = path if entry.endswith("/") else None
                yield path
            elif parent is not None:
                yield f"{parent}/{path}"


def markdown_lines(text):
    """Instruction prose outside YAML frontmatter and fenced code examples."""
    fence = None
    frontmatter = text.startswith("---\n") or text.startswith("---\r\n")
    for number, line in enumerate(text.splitlines()):
        if frontmatter:
            if number and line == "---":
                frontmatter = False
            yield ""
            continue
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            yield ""
        elif marker:
            fence = marker[1]
            yield ""
        else:
            yield line


def markdown_headings(text):
    previous = ""
    for line in markdown_lines(text):
        atx = re.match(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*#*\s*$", line)
        setext = previous and re.fullmatch(r" {0,3}(?:=+|-+)\s*", line)
        heading = atx[1] if atx else previous.strip() if setext else None
        previous = line if not atx and not setext else ""
        if heading is not None:
            yield heading


def heading_ids(text):
    """GitHub-style IDs for this package's ATX and single-line Setext headings.

    Handles inline emphasis/code/links, Unicode, entity decoding and duplicate IDs.
    This is not a general Markdown renderer: raw HTML IDs/headings and custom anchor
    extensions are not supported. Local fragments must name a recognized heading.
    """
    identifiers = set()
    for heading in markdown_headings(text):
        heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        heading = re.sub(r"<[^>]*>", "", heading)
        heading = re.sub(r"(?<!\w)_{1,3}(.+?)_{1,3}(?!\w)", r"\1", heading)
        heading = html.unescape(heading).replace("*", "").replace("`", "")
        heading = heading.strip().lower().replace("\t", " ")
        base = "".join(character for character in heading
                       if character in " _-" or unicodedata.category(character)[0] in "LNM")
        base = base.replace(" ", "-")
        identifier = base
        suffix = 0
        while identifier in identifiers:
            suffix += 1
            identifier = "{}-{}".format(base, suffix)
        identifiers.add(identifier)
    return identifiers


def checked_local_path(path, boundary):
    """Check each component below the selected root before following the path.

    The explicitly selected root may be an installation alias. Links and reparse
    points below its resolved boundary are package resources, so refuse them even
    in directories omitted from the repository inventory, such as .git. Require
    exact component spelling even on case-insensitive hosts, so links remain
    valid after publication or copying to a case-sensitive filesystem.
    """
    if not path.is_relative_to(boundary):
        raise AssertionError("Link escapes package: {}".format(path))
    current = boundary
    parts = path.relative_to(boundary).parts
    for index, part in enumerate(parts):
        if part == "..":
            current = current.parent
            if not current.is_relative_to(boundary):
                raise AssertionError("Link escapes package: {}".format(path))
            continue
        current = current / part
        try:
            metadata = current.lstat()
        except FileNotFoundError:
            raise AssertionError("Missing link: {}".format(current)) from None
        if stat.S_ISLNK(metadata.st_mode):
            raise AssertionError("Local link contains a symlink: {}".format(current))
        if getattr(metadata, "st_file_attributes", 0) & 0x400:
            raise AssertionError("Local link contains a Windows reparse point: {}".format(current))
        if not (stat.S_ISREG(metadata.st_mode) or stat.S_ISDIR(metadata.st_mode)):
            raise AssertionError("Nonregular local link target: {}".format(current))
        if part not in {child.name for child in current.parent.iterdir()}:
            raise AssertionError("Nonportable local link spelling: {}".format(current))
        if index < len(parts) - 1 and not stat.S_ISDIR(metadata.st_mode):
            raise AssertionError("Non-directory local link component: {}".format(current))
    return current


def local_links(document, boundary):
    """Validate simple inline Markdown links and heading fragments, without network I/O.

    For this repository's instruction bundles, a local directory link resolves its
    README.md; it is not enough that a directory exists. URI paths/fragments are
    decoded once; local paths must be relative, and every component (including a
    directory README) must stay inside boundary without linked resources. This
    scoped check is not a general Markdown/HTML link parser.
    """
    selected_boundary = boundary.absolute()
    boundary = selected_boundary.resolve()
    document = document.absolute()
    if document.is_relative_to(selected_boundary):
        document = boundary / document.relative_to(selected_boundary)
    if not document.is_relative_to(boundary):
        raise AssertionError("Document escapes package: {}".format(document))
    document = checked_local_path(document, boundary)
    if not stat.S_ISREG(document.lstat().st_mode):
        raise AssertionError("Nonregular Markdown document: {}".format(document))
    text = "\n".join(markdown_lines(document.read_text(encoding="utf-8")))
    # Inline code is an example, not a navigable link.
    text = re.sub(r"(`+).*?\1", "", text)
    for match in LINK.finditer(text):
        url = urlsplit(match.group(1).strip().strip("<>"))
        if url.scheme == "file" or (len(url.scheme) == 1 and url.scheme.isalpha()):
            raise AssertionError("Nonportable local link: {} -> {}".format(document, match.group(1)))
        if url.scheme or url.netloc:
            continue
        local_path = unquote(url.path)
        if Path(local_path).is_absolute() or PureWindowsPath(local_path).anchor:
            raise AssertionError("Nonportable local link: {} -> {}".format(document, url.path))
        target = checked_local_path(document.parent / local_path, boundary) if local_path else document
        if not target.is_relative_to(boundary):
            raise AssertionError("Link escapes package: {} -> {}".format(document, url.path))
        if target.is_dir():
            target = checked_local_path(target / "README.md", boundary)
            if not target.is_relative_to(boundary):
                raise AssertionError("Directory README escapes package: {} -> {}".format(document, url.path))
            if not target.is_file():
                raise AssertionError("Missing directory README: {} -> {}".format(document, url.path))
        if not target.exists():
            raise AssertionError("Missing link: {} -> {}".format(document, url.path))
        if not stat.S_ISREG(target.lstat().st_mode):
            raise AssertionError("Nonregular local link target: {} -> {}".format(document, url.path))
        if url.fragment:
            if target.suffix.lower() != ".md":
                raise AssertionError("Unsupported local fragment target: {} -> {}".format(document, url.path))
            fragment = unquote(url.fragment)
            if fragment not in heading_ids(target.read_text(encoding="utf-8")):
                raise AssertionError("Missing heading fragment: {} -> {}#{}".format(document, url.path, fragment))
        yield target


def simple_string(value):
    """Read the single-line string scalars used by this package.

    Accept JSON-style double quotes, YAML single quotes, and plain text.
    Quote values that a YAML reader could treat as another type.
    """
    value = value.strip()
    error = "Expected a YAML string scalar. Quote ambiguous values."
    if value.startswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError as exc:
            raise AssertionError(error) from exc
    if value.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", value):
            raise AssertionError(error)
        return value[1:-1].replace("''", "'")
    value = re.split(r"\s+#", value, maxsplit=1)[0]
    if (not value or value[0] in "[]{}#,!&*|>@\x60%"
            or re.search(r"^[-?:](?:\s|$)|:(?:\s|$)", value)
            or IMPLICIT_YAML_TYPE.fullmatch(value)):
        raise AssertionError(error)
    return value


class CandidateTestCase(unittest.TestCase):
    """Finish checking the selected tree before a test can read or copy any of it."""

    def setUp(self):
        self.bundle_files = list(regular_files(SKILL))


class SkillPackageTests(CandidateTestCase):
    def test_frontmatter_identity_and_description(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        header = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", text, re.S)
        self.assertIsNotNone(header, "SKILL.md must have closed YAML frontmatter")
        fields = {}
        for line in header.group(1).splitlines():
            key, separator, value = line.partition(":")
            self.assertTrue(separator, "Malformed frontmatter field")
            self.assertNotIn(key, fields, "Duplicate frontmatter field")
            fields[key] = simple_string(value)
        name = fields["name"]
        self.assertEqual(name, SKILL.name)
        self.assertRegex(name, r"\A[a-z0-9]+(?:-[a-z0-9]+)*\Z")
        self.assertLessEqual(len(name), 64)
        description = fields["description"]
        self.assertIsInstance(description, str)
        self.assertTrue(description.strip())
        self.assertLessEqual(len(description), 1024)
        self.assertLessEqual(len(text.splitlines()), 500)

    def test_ui_metadata_mentions_the_shipped_skill(self):
        text = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^interface:\s*$")
        fields = dict(re.findall(r"(?m)^  ([a-z_]+):\s*(.+)$", text))
        summary = simple_string(fields["short_description"])
        self.assertGreaterEqual(len(summary), 25)
        self.assertLessEqual(len(summary), 64)
        self.assertIn("$" + SKILL.name, simple_string(fields["default_prompt"]))

    def test_bundle_contains_only_readable_instruction_resources(self):
        paths = self.bundle_files
        self.assertTrue(paths)
        for path in paths:
            relative = path.relative_to(SKILL)
            with self.subTest(path=relative):
                # The installed bundle has an entrypoint, licence, display metadata and guides.
                guide = relative.parts[0] == "references" and relative.suffix == ".md"
                self.assertTrue(guide or relative.as_posix() in {"SKILL.md", "LICENSE.md", "agents/openai.yaml"},
                                f"Outside the shipped resource roles: {relative}")
                reserved = {"tests", "test-evidence.md", "generated", "evidence", "__pycache__"}
                self.assertFalse(reserved.intersection(part.casefold() for part in relative.parts),
                                 f"Test or generated evidence in shipped resources: {relative}")
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("\x00", text)

    def test_manual_folder_copy_includes_the_repository_license(self):
        license_text = checked_local_path(REPO / "LICENSE", REPO).read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / SKILL.name
            if os.name == "nt":
                subprocess.run(
                    ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                     "Copy-Item -LiteralPath $env:SKILL_SOURCE -Destination $env:SKILL_TARGET "
                     "-Recurse -ErrorAction Stop"],
                    env={**os.environ, "SKILL_SOURCE": str(SKILL), "SKILL_TARGET": str(target)},
                    check=True,
                )
            else:
                subprocess.run(["cp", "-R", str(SKILL), str(target)], check=True)
            self.assertEqual((target / "LICENSE.md").read_bytes(), license_text)

    def test_all_bundled_markdown_links_resolve_inside_the_skill(self):
        for document in self.bundle_files:
            if document.suffix != ".md":
                continue
            with self.subTest(document=document.relative_to(SKILL)):
                list(local_links(document, SKILL))

    def test_all_references_are_reachable_from_the_entrypoint(self):
        pending = [SKILL / "SKILL.md"]
        visited = set()
        while pending:
            document = pending.pop().resolve()
            if document in visited:
                continue
            visited.add(document)
            for target in local_links(document, SKILL):
                if target.is_dir():
                    target = target / "README.md"
                if target.suffix == ".md":
                    self.assertTrue(target.is_file())
                    pending.append(target)
        references = set(path.resolve() for path in self.bundle_files
                         if path.suffix == ".md" and path.is_relative_to(SKILL / "references"))
        self.assertFalse(references - visited, "Unreachable references: {}".format(references - visited))

    def test_tree_chooser_links_each_example_once(self):
        chooser = SKILL / "references" / "trees" / "README.md"
        examples = [path for path in local_links(chooser, SKILL) if path.suffix == ".md"]
        expected = {path for path in self.bundle_files if path.parent == chooser.parent and path.suffix == ".md"} - {chooser}
        self.assertEqual(set(examples), expected)
        self.assertEqual(len(examples), len(set(examples)))

    def test_single_app_snapshots_keep_a_consistent_source_root(self):
        # These source entries identify the home of the code even if its folder
        # changes name. None is required in a partial snapshot. The checks
        # describe standalone example trees, never a framework's own layout.
        source_members = {
            "api-backend": {"server", "application/use-cases", "jobs", "api/webhooks",
                            "infrastructure/messaging", "infrastructure/storage", "infrastructure/cache"},
            "cli-tool": {"commands", "core"},
            "data-pipeline": {"ingestion"},
            "desktop-app": {"main", "application"},
            "library": {"index.*"},
            "mobile-app": {"app", "services"},
            "webapp": {"app/bootstrap", "server", "services"},
            "website": {"index.html", "content"},
        }
        for document in self.bundle_files:
            if document.parent != SKILL / "references" / "trees" or document.suffix != ".md":
                continue
            if document.name in {"README.md", "ai-service.md", "monorepo.md"}:
                continue
            text = document.read_text(encoding="utf-8")
            blocks = re.findall(r"(?ms)^(`{3,}|~{3,})([^\n]*)\n(.*?)^\1[ \t]*$", text)
            deployables = set()
            saw_single_root = False
            members = source_members.get(document.stem, ())
            for number, (_, language, block) in enumerate(blocks, 1):
                if language.strip() not in {"", "text", "tree", "plaintext"}:
                    continue
                paths = list(snapshot_paths(block))
                deployables.update(p.split("/")[1] for p in paths if p.startswith("apps/"))
                with self.subTest(example=document.name, snapshot=number):
                    if {"README.md", "docs/scope.md", "tests"}.issubset(paths):
                        self.assertIn("src", paths, "Missing source root in the starter kit")
                for path in paths:
                    parts = path.split("/")
                    member = any(path == item or path.endswith("/" + item) for item in members)
                    if not member and "src" not in parts:
                        continue
                    with self.subTest(example=document.name, snapshot=number, path=path):
                        if len(deployables) > 1 and parts[0] == "apps" and parts[2:3] == ["src"]:
                            continue
                        self.assertEqual(parts[0], "src", f"Moved single-app source root: {path}")
                        self.assertNotIn("src", parts[1:], f"Moved single-app source root: {path}")
                        saw_single_root = True
            self.assertTrue(saw_single_root, f"No single-app source root in {document.name}")

    def test_single_app_day_one_examples_include_the_starter_kit(self):
        required = {"README.md", "CHANGELOG.md", ".gitignore", "docs/scope.md", "src/", "tests/"}
        for document in self.bundle_files:
            if document.parent != SKILL / "references" / "trees" or document.suffix != ".md":
                continue
            if document.name in {"README.md", "ai-service.md", "monorepo.md"}:
                continue
            first = re.search(r"(?ms)^```[^\n]*\n(.*?)^```\s*$", document.read_text(encoding="utf-8"))
            self.assertIsNotNone(first)
            pieces = set(re.findall(r"(?m)^  (\S+)", first.group(1)))
            with self.subTest(example=document.name):
                self.assertFalse(required - pieces, "Missing day-one pieces: {}".format(required - pieces))

    def test_rule_citations_use_existing_stable_ids(self):
        documents = {path: path.read_text(encoding="utf-8")
                     for path in self.bundle_files if path.suffix == ".md"}
        definitions = Counter()
        marker = re.compile(r"<!-- defines ((?:§\d+, )*§\d+) -->")
        for path, text in documents.items():
            prose = "\n".join(markdown_lines(text))
            if path == SKILL / "SKILL.md":
                for heading in markdown_headings(text):
                    self.assertNotRegex(heading, marker, "Keep rule definition markers off headings")
                for anchor in marker.findall(prose):
                    definitions.update(int(value) for value in re.findall(r"§(\d+)", anchor))
            elif path.is_relative_to(SKILL / "references"):
                definitions.update(int(value) for value in re.findall(r"(?m)^## §(\d+)\b", prose))

        published = set(range(1, 107))
        declared = set(definitions)
        missing = sorted(published - declared)
        self.assertFalse(missing, "Missing rule definitions: {}".format(missing))
        duplicates = sorted(rule for rule, count in definitions.items() if count > 1)
        self.assertFalse(duplicates, "Duplicate rule definitions: {}".format(duplicates))
        unknown = sorted(declared - published)
        self.assertFalse(unknown, "Unknown rule definitions: {}".format(unknown))

        for document, text in documents.items():
            cited = set(int(value) for value in re.findall(r"§(\d+)", text))
            for start, end in re.findall(r"§(\d+)[–-]§?(\d+)", text):
                self.assertLessEqual(int(start), int(end))
                self.assertIn(int(end), declared, "Range cites an undefined rule: §{}".format(end))
                cited.update(range(int(start), int(end) + 1))
            with self.subTest(document=document.relative_to(SKILL)):
                unresolved = sorted(cited - declared)
                self.assertFalse(unresolved, "Citations without rule definitions: {}".format(unresolved))

    def test_release_version_matches_changelog(self):
        entrypoint = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        versions = re.findall(r"(?m)^Standard version: (\d+\.\d+\.\d+)$", entrypoint)
        self.assertEqual(len(versions), 1, "SKILL.md needs one standard version line")
        changelog = checked_local_path(REPO / "CHANGELOG.md", REPO).read_text(encoding="utf-8")
        releases = re.findall(r"(?m)^## (\d+\.\d+\.\d+) — \d{4}-\d{2}-\d{2}$", changelog)
        self.assertTrue(releases, "CHANGELOG.md needs a versioned release heading")
        self.assertEqual(versions[0], releases[0], "Standard version must match the newest release")

    def test_file_size_alarms_start_a_review_and_never_decide(self):
        guide = (SKILL / "references" / "architecture-and-boundaries.md").read_text(encoding="utf-8")
        section = re.search(r"(?ms)^## §7 Prevent God files\n(.*?)(?=^## )", guide).group(1)
        # The responsibility rule is unchanged and still comes before any number.
        rule, heading, alarms = section.partition("### File-size alarms\n")
        self.assertTrue(heading, "§7 needs its file-size alarms")
        for sentence in ("File size alone is not the deciding rule.",
                         "Do not split a cohesive file merely to satisfy an arbitrary line-count target."):
            self.assertIn(sentence, rule)
        self.assertNotRegex(rule, r"\d{3}", "the rule itself carries no line count")
        for threshold in ("| About 300 lines | Soft target | Nothing. |",
                          "| 400 to 500 lines | Review | List the file's responsibilities with line ranges",
                          "| Over 1,000 lines | Written reason |",
                          "generated code, a pure data table, or proven cohesion",
                          "review any that pass about 40 to 50 lines",
                          "**No minimum file size.**",
                          "no number decides anything alone"):
            with self.subTest(threshold=threshold):
                self.assertIn(threshold, alarms)
        rows = {row.split(" | ")[0].lstrip("| "): row for row in alarms.splitlines() if row.startswith("| ")}
        # Match the depth to the change before applying the size thresholds.
        trigger = "adds a responsibility, materially grows the file, or exposes coupling that affects the work"
        self.assertIn(trigger, alarms)
        self.assertIn("check the affected behavior without making a line-range inventory", alarms)
        self.assertIn("Stricter project or owner limits still apply (§61).", alarms)
        for instruction in (
            "Use the size after the change.",
            "Check a new file once, when finished and before delivery.",
            "Cover hand-written code, tests and stylesheets.",
            "Exclude generated files, lockfiles, pure data files and documents such as Markdown and logs.",
            "Use the project's accepted counting rule.",
            "Otherwise count every physical line, including blanks and comments.",
            "Generated code or data inside a hand-written file counts too.",
            "An earlier review stands until a change adds a responsibility or exposes coupling that affects the work.",
            "Growth within the same job leaves that review valid.",
            "The first time the file passes 1,000, write the reason for keeping it whole even if the earlier review still stands.",
            "After any split, run the program through its original entry point or public import "
            "and run the existing tests before calling it done.",
        ):
            self.assertIn(instruction, alarms)
        # Once review is due, it covers a longer unreviewed file too.
        review = rows["400 to 500 lines"]
        for action in ("List the file's responsibilities with line ranges",
                       "then check the warning signs above",
                       "When the review is due, include a longer file that has not had it"):
            self.assertIn(action, review)
        # Missing paperwork alone never earns a split.
        reason = rows["Over 1,000 lines"]
        for action in ("To keep the file whole, write why", "Split only where separate jobs need a boundary."):
            self.assertIn(action, reason)
        self.assertIn("Through exactly 1,000 lines, no record is needed.", alarms)
        self.assertIn("At 1,001 or more, put the reason in a short comment at the top of the file.", alarms)
        self.assertNotRegex(alarms, r"(?i)\b(optional|may skip|can skip|not required)\b")
        self.assertEqual(rows["About 300 lines"], "| About 300 lines | Soft target | Nothing. |")
        # One home for the numbers: the other guides and trees cite §7 and do not restate them.
        for document in sorted(SKILL.rglob("*.md")):
            if document.name not in ("SKILL.md", "architecture-and-boundaries.md"):
                with self.subTest(document=document.relative_to(SKILL).as_posix()):
                    self.assertNotRegex(document.read_text(encoding="utf-8"),
                                        r"(?i)\b(300|400|500|1,?000)[ -]lines?\b")
        summary = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        readme = checked_local_path(REPO / "README.md", REPO).read_text(encoding="utf-8")
        public_summary = next(line for line in readme.splitlines()
                              if line.startswith("- **Give every job one home.**"))
        sizing = next(line for line in readme.splitlines() if line.startswith("- **Size the work first.**"))
        for condition in ("searches across files for anything connected to it", "stands alone",
                          "leaves saved data unchanged"):
            self.assertIn(condition, sizing)
        self.assertIn(trigger, public_summary)
        self.assertIn("A file that does one job is never cut to meet a number.", public_summary)
        self.assertIn("A tiny fix in a long file gets a focused check.", public_summary)
        bullet = next(line for line in summary.splitlines() if line.startswith("- **No God files (§7).**"))
        self.assertIn(trigger, bullet)
        self.assertIn("An isolated fix gets a focused behavior check.", bullet)
        self.assertIn("never split a cohesive file just to meet a line count.", bullet)
        self.assertIn("(references/architecture-and-boundaries.md#file-size-alarms)", bullet)
        # A reversal that keeps every phrase above still changes these bytes. After a deliberate,
        # reviewed change to §7 or its summary line, replace the fingerprint.
        self.assertIn("A review that finds one responsibility ends there: the file stays whole.", alarms)
        self.assertEqual(hashlib.sha256(section.encode("utf-8")).hexdigest(),
                         "4ef93180c07f52bd3ef7df073cf13237f028a0ce351b271cdf23b845b3aea3d0",
                         "§7 wording changed: review it, then update this fingerprint")
        self.assertEqual(hashlib.sha256(bullet.encode("utf-8")).hexdigest(),
                         "3189b1cebabe6d471b02839c968bbb95e033235ced1829118df0edd1285a3f60",
                         "the §7 summary changed: review it, then update this fingerprint")

    def rule_prose(self, path, heading):
        document = (SKILL / path).read_text(encoding="utf-8")
        prose = "\n".join(markdown_lines(document))
        section = re.search(rf"(?ms)^{re.escape(heading)}\n(.*?)(?=^## |\Z)", prose)
        self.assertIsNotNone(section, f"{path} needs {heading}")
        return " ".join(section[1].split())

    def assert_reviewed_wording(self, rule, prose, fingerprint):
        # As with §7, reject contradictory additions that keep the required phrases.
        self.assertEqual(hashlib.sha256(prose.encode("utf-8")).hexdigest(), fingerprint,
                         f"{rule} wording changed: review it, then update this fingerprint")

    def test_screen_size_checks_cover_web_and_fixed_screen_products(self):
        rule = self.rule_prose(
            "references/frontend.md",
            "## §72 Quality: accessibility, security, performance, languages, screen sizes",
        )
        for requirement in (
            "Before calling a website or web app done, check the rendered layout at phone "
            "(about 390 px), tablet (768 px) and laptop (1280 px or wider) widths.",
            "Show the result at each width",
            "For a fixed-screen product, such as an app for one known tablet or a desktop window, "
            "check its real device or window sizes instead of the three web widths.",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, rule)

    def test_security_clauses_stay_in_their_sections(self):
        def section_text(prose, heading):
            level = len(heading.split()[0])
            boundary = rf"^#{{1,{level}}} "
            section = re.search(rf"(?ms)^{re.escape(heading)}\n(.*?)(?={boundary}|\Z)", prose)
            self.assertIsNotNone(section, f"Missing heading {heading}")
            return section[1]

        backend = (SKILL / "references" / "backend.md").read_text(encoding="utf-8")
        platform = (SKILL / "references" / "platform-services.md").read_text(encoding="utf-8")
        backend_prose = "\n".join(markdown_lines(backend))
        platform_prose = "\n".join(markdown_lines(platform))
        api = section_text(backend_prose, "## §66 API contract and errors")
        security = section_text(backend_prose, "## §68 Backend security")
        sessions = section_text(platform_prose, "## §92 Sessions and multi-tenancy")
        keycloak = section_text(sessions, "### Keycloak and LDAP — when each fits")

        clauses = (
            ("§66 internal rate limits", api, "- **Rate limits are due",
             ("network location alone establishes none (§68)",),
             "44b88f6544521aebe039586afe3e9ebd20cd3106736b211317a8bf876e451de7"),
            ("§68 internal network trust", security, "- **Network location alone",
             ("Network location alone establishes no trust",),
             "7a06d6dfd6b5d95cae6a7fba9db467a07087209a72ba72b13943a0eaf1bca109"),
            ("§68 failed sign-ins", security, "- **Limit repeated failed sign-ins",
             ("per-account limit on failed attempts, counted across all sources",
              "throttles each source separately",
              "never reveals whether the account exists or is locked",
              "Never enforce the limit only in the browser"),
             "0219242bc0e07126972bbff13053e06e0b162befa059171d00a34290ae950a77"),
            ("§68 identity-provider administration", security,
             "- **Identity-provider administration stays out of the product",
             ("not in the application's screens", "dedicated least-privilege service identity"),
             "ca81b440a740303f121f54a9f74a8fed17ca8a1e9c86938183ea1d7ff4f5cc8e"),
            ("§92 Keycloak example", keycloak, "- **Apply the §68 sign-in and administration rules",
             ("enable and configure its brute-force detection", "never from the product's screens"),
             "066f7516c46f3a1549be1c15297324233934fdf6cfe64323c8ebb5f5a23956f9"),
        )
        for label, section, opener, requirements, fingerprint in clauses:
            with self.subTest(clause=label):
                bullets = re.findall(r"(?m)^- .+(?:\n {2,}\S.*)*", section)
                matches = [bullet for bullet in bullets if bullet.startswith(opener)]
                self.assertEqual(len(matches), 1, f"Expected one {label} bullet in its section")
                reviewed = " ".join(matches[0].split())
                self.assert_reviewed_wording(label, reviewed, fingerprint)
                for requirement in requirements:
                    self.assertIn(requirement, reviewed)

    def test_speed_target_measured_and_gated_where_reliable(self):
        rule = self.rule_prose("references/data-state-and-runtime.md",
                               "## §45 Performance without premature optimization")
        for requirement in ("wait time or throughput materially matters for an important flow",
                            "project's accepted target", "record it as open until agreed",
                            "counts as completion", "repeatable conditions",
                            "representative device and workload", "record a pass or fail",
                            "If existing CI can measure the agreed conditions reliably",
                            "block a failing change", "release verification and record the device result",
                            "Meeting the target removes the performance reason for a rewrite",
                            "Correctness and maintainability can still justify one"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, rule)
        ci = self.rule_prose("references/team-and-lifecycle.md", "## §75 CI quality gates")
        self.assertIn("[speed target check (§45)](data-state-and-runtime.md#45-performance-without-premature-optimization)",
                      ci)
        self.assertIn("when due, using its conditions for a blocking CI check or release verification", ci)
        layout = (SKILL / "references" / "layout-map.md").read_text(encoding="utf-8")
        self.assertIn("| `tests/performance/` | the first agreed speed target that needs a repeatable check (§45) |",
                      layout)
        self.assert_reviewed_wording("§45", rule, "fcc3feb4ea596e357b1c1fda4db8825da9a17cb3459ecc3a56a606da52a3f7c3")
        # Keep the whole §75 guard, allowing only equivalent counts and order
        # within the four new outcomes. Leave all surrounding prose in the hash.
        before, start, rest = ci.partition("show four outcomes. ")
        outcomes, end, after = rest.partition(". Plant the violation ")
        outcomes = re.sub(r"\bno (files scanned|tests selected)", r"zero \1", outcomes)
        reviewed = before + start + ". ".join(sorted(outcomes.split(". "))) + end + after
        self.assert_reviewed_wording("§75", reviewed, "29468196cce28df60ad950ff202ee13d943b196257de1ec4036b0cf23ff66faa")

    def test_paid_action_estimate_includes_the_whole_workflow(self):
        rule = self.rule_prose("SKILL.md", "## Human Gate (§30, §44)")
        for requirement in ("before enabling the first workflow that can materially incur operating charges",
                            "again when rates or usage change enough to matter",
                            "cost to complete one action from start to finish", "each paid step through delivery",
                            "failed attempts and retries you expect to be charged for",
                            "fixed or shared bills separately", "agree any allocation with the owner",
                            "current rates or an approved quote", "assumptions and known unknowns",
                            "free tier with paid overages can qualify",
                            "Any fully local project with no paid operation skips this estimate."):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, rule)
        self.assertIn("Wait for the owner's approval before implementing, provisioning or enabling the paid workload.",
                      rule)
        self.assert_reviewed_wording("§30", rule, "07767ab6f463ebf3aeb65ec930de94479164f8265867c0ef6ea8753df1c8400d")

    def test_release_recovery_requires_a_safe_rehearsed_route(self):
        rule = self.rule_prose("references/team-and-lifecycle.md", "## §78 Releasing a project")
        for requirement in ("the first release someone else installs, deploys or depends on",
                            "signal that triggers recovery, who decides",
                            "whether rollback is safe, to which version and under what conditions",
                            "time window where it helps", "irreversible migration",
                            "writes the earlier version cannot read", "whether each data migration can be reversed",
                            "A timer alone cannot decide whether rollback is safe",
                            "Check compatibility both inside and after any time window",
                            "Rehearse the recovery route for the release channel and its saved data",
                            "data recovery checks (§89)", "distribution checks above (§90)",
                            "Automated rollback needs a preapproved trigger and a tested safe path"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, rule)
        self.assert_reviewed_wording("§78", rule, "7abdaf272865f2b66b85dabc8e1064ae9821a54f62a3c577d9fb1fed4bce661b")

    def test_end_to_end_coverage_earns_the_whole_system(self):
        rule = self.rule_prose("references/team-and-lifecycle.md", "## §74 Test levels")
        self.assertIn("Put most checks at the fastest level that proves the behavior.", rule)
        self.assertIn("Use end-to-end checks for critical user journeys and consequential failure paths "
                      "that need the whole system to prove.", rule)
        self.assertNotIn("a few end-to-end", rule)
        self.assert_reviewed_wording("§74", rule, "f19251d16cd467eab6c7ab0683f3e90fd93b45f7f96313c2f52442e0f74756cf")

    def test_coverage_guidance_is_reachable_at_intake_and_completion(self):
        entrypoint = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        guide = SKILL / "references" / "coverage-and-evidence.md"
        self.assertTrue(guide.is_file(), "The engineering coverage guide must ship in the bundle")
        new_project = entrypoint.split("### New project", 1)[1].split("### Engineering-quality", 1)[0]
        completion = entrypoint.split("## Completion", 1)[1].split("### Closing an audit", 1)[0]
        for section in (new_project, completion):
            self.assertIn("references/coverage-and-evidence.md#87-project-coverage-and-approved-documents", section)
        # Package routing protection only; real executor exercises verify behavior.
        for rule in range(87, 91):
            headings = re.findall(r"(?m)^## §(\d+)\b", guide.read_text(encoding="utf-8"))
            self.assertEqual(headings.count(str(rule)), 1)

    def test_all_repository_markdown_links_resolve(self):
        # Finish the inventory first: an early README can link to a later FIFO
        # or other unsafe node before a lazy walk would otherwise discover it.
        documents = list(regular_files(REPO, skip_names={".git"}))
        for document in documents:
            if document.suffix != ".md":
                continue
            with self.subTest(document=document.relative_to(REPO)):
                list(local_links(document, REPO))


if __name__ == "__main__":
    unittest.main()
