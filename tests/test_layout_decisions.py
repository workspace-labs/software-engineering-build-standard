"""Static checks on the decisions a reader encounters in each layout guide."""

import unittest

import test_skill_package as package
from test_instruction_wording import section, words


LAYOUT = "references/layout-map.md"


class LayoutDecisionTests(unittest.TestCase):
    def test_handful_is_an_example_in_both_test_folder_instructions(self):
        checks = section(LAYOUT, "## Tests")
        for prefix, decision in (
            ("| `tests/unit/`", "ease of finding a test"),
            ("A flat `tests/`", "while tests are easy to find"),
        ):
            with self.subTest(location=prefix):
                line = next((line for line in checks.splitlines() if line.startswith(prefix)), "")
                for phrase in ("a handful", "about 5 to 7", decision):
                    self.assertIn(phrase, words(line))

    def test_first_real_user_failure_and_logging_tie_breaker_in_each_guide(self):
        backend = section("references/backend.md", "## §67 ")
        layout = section(LAYOUT, "## Inside one app — the backend")
        tree_path = package.checked_local_path(package.SKILL / "references/trees/api-backend.md", package.SKILL)
        # The API example puts the trigger inside the tree and the tie-breaker below it.
        stage = tree_path.read_text(encoding="utf-8").split("## Stage 2 —", 1)[1].split("## Stage 3 —", 1)[0]
        for name, guide in (("backend", backend), ("layout map", layout), ("API example", stage)):
            with self.subTest(guide=name):
                text = words(guide)
                for phrase in (
                    "the first error worth keeping", "a save that could fail for a real user",
                    "when unsure, start the log", "a missing log cannot be written afterwards",
                    "a one-file tool with no realistic failure needs no log",
                ):
                    self.assertIn(phrase, text)

    def test_one_line_per_feature_in_scope_from_the_first_feature(self):
        root_docs = words(section(LAYOUT, "## Root files and documentation"))
        for phrase in (
            "from the first feature", "one list in `docs/scope.md`",
            "every feature one line with its name and what it does",
            "one-file tool with one feature, its existing scope sentence counts",
        ):
            self.assertIn(phrase, root_docs)

    def test_feature_page_requires_a_hidden_rule_and_explains_why(self):
        root_docs = section(LAYOUT, "## Root files and documentation")
        row = next((line for line in root_docs.splitlines() if line.startswith("| `docs/features/`")), "")
        for phrase in (
            "only for a feature with a hidden rule", "could not guess by looking",
            "if someone had to ask “why does it work this way?”, give it a page",
            "explaining the rule and why it exists",
        ):
            self.assertIn(phrase, words(row))
