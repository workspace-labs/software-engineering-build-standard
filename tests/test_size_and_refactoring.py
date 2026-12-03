"""Check the sizing decision and the two individually citable refactoring rules."""

import unittest

from test_instruction_wording import section, words


class SizingAndRefactoringTests(unittest.TestCase):
    def test_tiny_requires_a_dependency_search_and_two_findings(self):
        sizing = section("SKILL.md", "## Size the work before acting")
        tiny = next(line for line in sizing.splitlines() if line.startswith("| Tiny |"))
        for condition in ("search this and other files for uses and dependencies",
                          "choose tiny only if nothing else connects to the change", "nothing saved changes"):
            with self.subTest(condition=condition):
                self.assertIn(condition, words(tiny))

    def test_temporary_control_and_new_saved_preference_have_distinct_sizes(self):
        sizing = section("SKILL.md", "## Size the work before acting")
        tiny = next(line for line in sizing.splitlines() if line.startswith("| Tiny |"))
        architectural = next(line for line in sizing.splitlines() if line.startswith("| Architectural |"))
        self.assertIn("show/hide control the screen forgets when it closes", words(tiny))
        self.assertIn("a screen that starts saving a filter choice changes the storage contract", words(architectural))

    def test_connected_fix_is_resized_and_checked(self):
        existing = words(section("SKILL.md", "### Existing project"))
        self.assertIn("a connected change is substantial unless architectural criteria apply", existing)
        self.assertIn("check the fix and anything the search found connected to it", existing)

    def test_refactoring_rules_have_separate_definitions(self):
        refactoring = section("SKILL.md", "### Refactoring or restructuring")
        rules = (("20", "Incremental refactoring", "small coherent slices"),
                 ("21", "Slice-level checks", "after each significant slice"))
        paragraphs = refactoring.strip().split("\n\n")
        for number, title, topic in rules:
            with self.subTest(rule=number):
                matches = [p for p in paragraphs if f"<!-- defines §{number} -->" in p]
                self.assertEqual(len(matches), 1)
                self.assertIn(title, matches[0])
                self.assertIn(topic, words(matches[0]))
                self.assertEqual(matches[0].count("<!-- defines"), 1)
