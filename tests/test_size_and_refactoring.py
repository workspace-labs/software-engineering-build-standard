"""Check the sizing decision and the two individually citable refactoring rules."""

import test_skill_package as package
from test_instruction_wording import section, words


def sizing_row(size):
    sizing = section("SKILL.md", "## Size the work before acting")
    matches = [line for line in sizing.splitlines() if line.startswith(f"| {size} |")]
    if len(matches) != 1:
        raise AssertionError(f"Expected one {size} row, found {len(matches)}")
    return words(matches[0])


class SizingAndRefactoringTests(package.CandidateTestCase):
    def test_tiny_requires_a_dependency_search_and_two_findings(self):
        tiny = sizing_row("Tiny")
        for condition in ("search this and other files for uses and dependencies",
                          "choose tiny only if nothing else connects to the change", "nothing saved changes"):
            with self.subTest(condition=condition):
                self.assertIn(condition, tiny)

    def test_temporary_control_and_new_saved_preference_have_distinct_sizes(self):
        tiny = sizing_row("Tiny")
        substantial = sizing_row("Substantial")
        architectural = sizing_row("Architectural")
        self.assertIn("show/hide control the screen forgets when it closes", tiny)
        self.assertIn("a screen that starts saving a filter choice", substantial)
        self.assertIn("adding a new saved value is substantial if existing values, their format, "
                      "meaning and compatibility stay unchanged", substantial)
        self.assertIn("check the default and what happens if the value is missing or broken", substantial)
        self.assertIn("change to the format, meaning or compatibility of existing saved data", architectural)
        for size, row in (("Tiny", tiny), ("Architectural", architectural)):
            with self.subTest(wrong_size=size):
                self.assertNotIn("filter choice", row)

    def test_tiny_examples_and_public_typo_example(self):
        tiny = sizing_row("Tiny")
        for example in ("typo", "small ui adjustment", "small isolated bug", "simple configuration change"):
            with self.subTest(example=example):
                self.assertIn(example, tiny)
        readme = package.checked_local_path(package.REPO / "README.md", package.REPO)
        sizing = next(line for line in readme.read_text(encoding="utf-8").splitlines()
                      if line.startswith("- **Size the work first.**"))
        self.assertRegex(words(sizing), r"typo[^.]*button label[^.]*(?:smallest|minimal) safe change")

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
