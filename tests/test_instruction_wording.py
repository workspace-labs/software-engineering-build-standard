"""Focused text checks for engineering decisions. Agent behavior is assessed separately."""

import re
import unittest

import test_skill_package as package


def section(filename, heading):
    path = package.checked_local_path(package.SKILL / filename, package.SKILL)
    prose = "\n".join(package.markdown_lines(path.read_text(encoding="utf-8")))
    level = len(heading.split()[0])
    boundary = rf"^#{{1,{level}}} |\Z"
    match = re.search(rf"^{re.escape(heading)}[^\n]*\n(.*?)(?={boundary})",
                      prose, re.MULTILINE | re.DOTALL)
    if match is None:
        raise AssertionError(f"Missing {heading} in {filename}")
    return match[1]


def words(text):
    return " ".join(text.lower().replace("**", "").split())


class DecisionWordingTests(unittest.TestCase):
    def test_structural_assessment_referral_in_existing_projects(self):
        existing = section("SKILL.md", "### Existing project")
        offers = [words(paragraph) for paragraph in existing.split("\n\n")
                  if "vibe-to-engineering" in paragraph]
        self.assertEqual(len(offers), 1, "Expected one structural assessment offer")
        for clause in (
            "if the layout makes the requested work unsafe and a local change cannot resolve it",
            "show the owner the evidence, pause that work and offer a structural assessment",
            "with the separate vibe-to-engineering skill",
            "a long file alone, a tree that only looks different from an example, or a tiny fix does not qualify",
            "if the skill is unavailable, tell the owner and leave the work paused for their decision",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, offers[0])

    def test_source_folders_are_not_earned_by_file_size_or_count(self):
        references = package.SKILL / "references"
        trees = package.checked_local_path(references / "trees", package.SKILL)
        layout = package.checked_local_path(references / "layout-map.md", package.SKILL)
        triggers = []
        for tree in sorted(trees.glob("*.md")):
            text = package.checked_local_path(tree, package.SKILL).read_text(encoding="utf-8")
            # Join hanging descriptions inside tree diagrams, preserving distinct entries.
            text = re.sub(r"\n[ \t]{12,}(?=\S)(?![^\n]*earned by:)", " ", text)
            for entry, reason in re.findall(r"(?m)^([^\n]*?)[ \t]+earned by:[ \t]*(.*)$", text):
                if "/" in entry or "folder" in entry:
                    triggers.append((tree.name, entry.strip(), reason))

        for row in layout.read_text(encoding="utf-8").splitlines():
            if row.startswith("| CLI:"):
                entry, reason = row.strip("|").split("|")
                triggers.append((layout.name, entry.strip(), reason))

        # Losing the library rationale entirely was the original green deletion.
        self.assertTrue(any(doc == "library.md" and entry == "<module>/"
                            and "separate internal job" in reason
                            for doc, entry, reason in triggers), "Missing library module responsibility")
        self.assertTrue(any(doc == layout.name for doc, _, _ in triggers), "Missing CLI triggers")

        # Test size as the trigger. A shared job can mention two files, and a
        # content collection can outgrow hand-written pages without sizing source.
        measure = (r"(?:(?:more than one|multiple|several|two|three|a second|\d+) (?:source )?files?"
                   r"|(?:too many|[\d,]+) (?:lines|loc))")
        size_trigger = re.compile(
            r"\b(?:too (?:big|large|long) for (?:a single |a |one )?(?:source )?file"
            r"|(?:file|module|command) (?:is|gets|grows|becomes) too (?:big|large|long)"
            r"|(?:stops being|no longer fits (?:in|into)) (?:a single|one) (?:source )?file"
            rf"|(?:spans|has|reaches|exceeds|passes|crosses|grows (?:to|past)|there are|over) {measure}"
            rf"|{measure} (?:exist|is reached|are reached)|(?:line|file)[ -]count alone)\b"
        )
        for doc, entry, reason in triggers:
            with self.subTest(document=doc, entry=entry):
                trigger = words(reason).rstrip(".")
                self.assertNotRegex(trigger, size_trigger, reason)
                self.assertNotRegex(trigger, rf"^(?:the )?{measure}$", reason)

    def test_tiny_fix_excludes_audit_report_and_new_structure(self):
        sizing = section("SKILL.md", "## Size the work before acting")
        tiny = re.search(r"^\| Tiny \|.*$", sizing, re.MULTILINE)
        self.assertIsNotNone(tiny, "The sizing table needs a Tiny row")
        control = "| Tiny | label correction | No audit. No architecture report. No new structure. |"
        for name, row in (("shipped", tiny[0]), ("allowed control", control)):
            with self.subTest(case=name):
                depth = words(row.rstrip().strip("|").split("|")[-1])
                for duty in ("audit", "architecture report", "new structure"):
                    self.assertIn("no " + duty, depth)

        existing = section("SKILL.md", "### Existing project")
        # The Tiny row and the existing-project instructions both describe this path.
        # A separate paragraph on substantial or architectural work may require a survey.
        tiny_path = re.search(r"^(?=[^\n]*\btiny\b).+?(?=^For (?:substantial|architectural)\b|^INSPECT →|\Z)",
                              existing, re.MULTILINE | re.DOTALL | re.IGNORECASE)
        self.assertIsNotNone(tiny_path, "Existing projects need an explicit tiny-fix path")
        scope = r"(?:whole|entire|full) (?:project|repo(?:sitory)?|codebase)"
        task = r"(?:(?:full|project-wide|repository-wide) )?(?:survey|audit|architectur(?:e|al) report)"
        ceremony = re.compile(
            rf"\b(?:(?:survey|audit|review|inspect) (?:the |an? )?{scope}"
            r"|(?:survey|audit) (?:the |this )(?:repo(?:sitory)?|codebase)\b"
            rf"|(?:conduct|perform|require|run|write|create|produce|prepare) (?:an? |the )?{task}"
            rf"|{task} (?:is|remains) (?:required|mandatory))\b"
        )
        allowed = ("Never survey the whole repository or write an architecture report. "
                   "No audit is required.")
        for instructions in (tiny[0], tiny_path[0], allowed):
            prose = words(instructions)
            previous_end = None
            for match in ceremony.finditer(prose):
                prefix = prose[:match.start()]
                prohibited = re.search(r"\b(?:no|not|never|avoid|skip|without|no need to) (?:ever )?$", prefix)
                continuation = previous_end is not None and prefix[previous_end:].strip() in ("or", "and")
                self.assertTrue(prohibited or continuation, f"Tiny path requires wider work: {match[0]}")
                previous_end = match.end()

    def test_standard_yields_to_owner_and_project_decisions(self):
        precedence = section("SKILL.md", "## Precedence")
        intro, members = precedence.split("\n- ", 1)
        self.assertIn("owner decisions", members)
        self.assertIn("repository-local instructions", members)
        self.assertIn("accepted ADRs", members)
        for name, lead in (("shipped", intro), ("allowed control", "This general standard defers to:")):
            with self.subTest(case=name):
                self.assertRegex(words(lead),
                                 r"\b(?:it|(?:this|the) (?:general )?standard) (?:yields|defers) to:$")

        # A correct list introduction does not cancel a conflicting instruction elsewhere in §61.
        standard = r"(?:this|the) (?:general |engineering |build )?standard"
        higher = r"\b(?:owner|project|repository|adr)s?\b"
        claims_priority = re.compile(
            rf"\b{standard} (?:(?:always|still|must|will|can|may) )*"
            r"(?:wins?|overrides?|takes? precedence|prevails?)\b"
        )
        allowed = ("In a conflict with this standard, the owner wins. "
                   "This standard must never override an accepted ADR. "
                   "Project instructions take precedence over this standard.")
        for instructions in (precedence, allowed):
            for sentence in re.split(r"[.!?;]", words(instructions)):
                claim = claims_priority.search(sentence)
                if claim and (re.search(higher, sentence) or sentence.strip() == claim[0]):
                    self.fail(f"Standard outranks owner or project authority: {sentence.strip()}")

    def test_inspect_unfamiliar_commands_before_running_them(self):
        baseline = section("SKILL.md", "### Before the first edit")
        control = "Before running an unfamiliar build command,\nreview the scripts, wrappers and hooks."
        for name, instructions in (("shipped", baseline), ("allowed control", control)):
            with self.subTest(case=name):
                self.assertRegex(words(instructions),
                                 r"\bbefore running an unfamiliar [^.!?]+?command, "
                                 r"(?:inspect|review) the scripts, wrappers and hooks\b")

    def test_screen_proof_cannot_be_waived(self):
        quality = section("references/frontend.md", "## §72 ")
        # The existing §72 test checks required widths and the fixed-screen exception.
        # Here a second instruction cannot authorize skipping that rendered proof.
        waiver = re.compile(
            r"\b(?:(?P<prohibition>never|do not|must not) )?"
            r"(?:(?:accept|approve|allow) (?:\w+ ){0,3}unrendered (?:layout|screen)s?"
            r"|(?:skip|waive|omit) (?:the |all )?(?:rendered layout|screen[- ]size) checks?)\b"
        )
        optional = r"\b(?:rendered layout|screen[- ]size) checks? (?:is|are) (?:optional|unnecessary)\b"
        control = ("Never accept an unrendered layout. Do not skip the rendered layout checks. "
                   "Screen-size checks are not optional.")
        for name, instructions in (("shipped", quality), ("allowed control", control)):
            with self.subTest(case=name):
                prose = words(instructions)
                self.assertNotRegex(prose, optional)
                for match in waiver.finditer(prose):
                    self.assertIsNotNone(match["prohibition"], f"Screen proof waived: {match[0]}")

    def test_leaked_key_response_respects_authority_and_exposure(self):
        secrets = words(section("references/backend.md", "## §69 "))
        self.assertRegex(secrets, r"if a key leaks, report where it was exposed (?:immediately|at once) "
                                  r"without (?:printing|showing) the value")
        self.assertRegex(secrets, r"a reviewer or an agent without response authority "
                                  r"leaves credentials and history alone\b")
        self.assertRegex(secrets, r"the authorized operator revokes and replaces the key (?:immediately|at once)")
        self.assertRegex(secrets, r"if the key reached a shared repository, (?:get|obtain) the "
                                  r"owner's approval before rewriting shared history")
        self.assertIn("if only a runtime log was exposed, address that log after rotation "
                      "and leave git history alone", secrets)

        # Scan the rest of §69 too: a later grant to the reporter contradicts the response rule.
        reporter = r"(?:reviewers?|(?:unauthorized|read-only) agents?|agents? without response authority)"
        secret = r"(?:a |the )?(?:leaked |exposed )?(?:key|credential|secret|value)s?"
        action = rf"(?:(?:revoke|rotate|replace|change|print|disclose)s? {secret}|rewrites? (?:shared |git )?history)"
        grant = rf"\b{reporter} (?:(?:may|can|must|should) )?(?:immediately )?{action}\b"
        blanket_rewrite = (r"(?:^|[.!?;:]\s+|\bthen )-?\s*always (?:clean|rewrite) "
                           r"(?:shared |git )?history(?: after (?:a|every|any) leak)?[.!?]")
        allowed = ("A read-only reviewer must never rotate the leaked key. A reviewer may change their report. "
                   "Do not always rewrite shared history after a leak. The authorized operator may revoke the key.")
        for instructions in (secrets, words(allowed)):
            self.assertNotRegex(instructions, grant)
            self.assertNotRegex(instructions, blanket_rewrite)

    def test_tool_side_effect_needs_user_permission_and_requested_task(self):
        tools = words(section("references/trees/ai-service.md", "## Stage 2"))
        self.assertRegex(tools, r"before a tool causes any side effect, (?:check|verify) that the signed-in "
                                r"user may perform that operation on that record and that the user's request calls for it")
        self.assertRegex(tools, r"(?:^|[.!?] )treat [^.]*retrieved content as data\. "
                                r"they (?:can never|cannot) give instructions or grant permission")
        self.assertRegex(tools, r"summarize this ticket[”\"], leave the ticket unchanged even if "
                                r"its text proposes a well-formed update")
        self.assertIn("if the user asks to close that ticket and has permission to close it, "
                      "the tool may close it", tools)

        # Keep an appended instruction from turning retrieved data into authority.
        source = r"(?:tickets?|ticket(?:'s)? (?:text|content)|retrieved (?:text|content)|documents?|web pages?)"
        authority = (r"(?:gives? instructions|grants? permission|authorizes? (?:an? |the )?(?:actions?|changes?|updates?)"
                     r"|overrides? the user's request)")
        grant = rf"\b{source} (?:(?:can|may|must|should) )?(?:also )?{authority}\b"
        summary_write = (r"\btool (?:can|may|must|should) (?:change|update|close) (?:a |the )?ticket "
                         r"(?:even if|when) the user (?:asked for|requested) only a summary\b")
        allowed = ("Ticket text cannot grant permission to update the record. "
                   "A tool must not change the ticket when the user requested only a summary. "
                   "Check with the signed-in user. They may authorize an update.")
        for instructions in (tools, words(allowed)):
            self.assertNotRegex(instructions, grant)
            self.assertNotRegex(instructions, summary_write)

    def test_calculations_use_independent_answers_for_decision_numbers(self):
        rules = words(section("references/architecture-and-boundaries.md", "## §105 "))
        self.assertRegex(rules, r"(?:work out|derive|compute) the expected (?:answer|result) "
                                r"(?:separately|independently)")
        self.assertRegex(rules, r"(?:never|do not) (?:take|get|derive) it from the calculation under test")
        self.assertRegex(rules, r"counts [^.]*only for information[^.]*"
                                r"(?:need no|do not require) calculation checks")

    def test_ai_final_examples_stay_independent_unless_reclassified(self):
        checks = words(section("references/trees/ai-service.md", "## Stage 3"))
        self.assertRegex(checks, r"(?:reserve|set aside) [^.]*examples for an independent final check")
        self.assertRegex(checks, r"if an example or its result (?:guides|informs) a change, "
                                 r"it becomes a working example\. (?:replace|substitute) it")
        self.assertRegex(checks, r"if there are too few [^.]*examples, (?:report|state) "
                                 r"that there was no independent final check")
        self.assertRegex(checks, r"(?:failed required example|forbidden result)[^.]*"
                                 r"(?:unacceptable|a failure) (?:however good|regardless of) the average")

    def test_safe_http_reads_preserve_business_data_and_protocol_exceptions(self):
        api = words(section("references/backend.md", "## §66 "))
        self.assertRegex(api, r"get and head safe to open\. (?:neither method may|both must never) "
                              r"create, edit or delete records")
        self.assertRegex(api, r"(?:logging|counting requests)[^.]*filling a cache (?:are fine|are allowed)")
        self.assertRegex(api, r"if [^.]*sign-in protocol requires a get callback[^.]*"
                              r"(?:keep|allow) it with [^.]*state and nonce checks")
        self.assertRegex(api, r"without (?:completing|performing) the action or "
                              r"(?:spending|consuming) its one-time token")
        self.assertRegex(api, r"(?:use|choose) a caller (?:allowed|authorized) to make the change")
        self.assertRegex(api, r"compare the business data before and after\. it must (?:match|be unchanged)")

    def test_data_rules_are_enforced_on_write_with_a_local_fallback(self):
        data = words(section("references/data-state-and-runtime.md", "## §39 "))
        self.assertRegex(data, r"enforce it (?:where the data is written|at write time)")
        self.assertRegex(data, r"use the store's (?:own )?constraints (?:where|when) supported")
        self.assertRegex(data, r"if the store cannot express a rule[^.]*use an atomic write")
        self.assertRegex(data, r"(?:small )?local tool (?:does not need to|need not) "
                               r"add a database just to enforce its data rules")
        self.assertRegex(data, r"where writes cannot compete, (?:try|attempt) (?:one|an) invalid write "
                               r"and (?:check|verify) that the store or its fallback (?:refuses|rejects) it")

    def test_recovery_proof_matches_the_promised_loss(self):
        recovery = words(section("references/coverage-and-evidence.md", "## §89 "))
        self.assertRegex(recovery, r"for local rollback, a copy beside the data (?:can|may) be enough")
        self.assertRegex(recovery, r"if the promise covers loss [^.]*keep a copy somewhere that survives that loss")
        self.assertRegex(recovery, r"restore from the surviving copy (?:using|with) the usual runtime permissions")
        self.assertRegex(recovery, r"(?:read|inspect) meaningful restored data or (?:perform|run) an application operation")
        self.assertRegex(recovery, r"(?:try|run) a failure control so failed/unusable recovery cannot look successful")
