"""Offline checks for file-splitting decisions and the evidence behind the alarms."""

import test_skill_package as package

from test_instruction_wording import section


def alarm_guidance():
    return section("references/architecture-and-boundaries.md", "### File-size alarms")


class AlarmDecisionTests(package.CandidateTestCase):
    def test_file_count_conflict_goes_to_the_owner_before_editing(self):
        alarms = alarm_guidance()
        split_check = alarms.index("After any split, run the program")
        decision = alarms[split_check:].split("\n\n")[1]
        for instruction in (
            "Choose the number of files from the jobs you found",
            "A target count from a rule or the owner does not decide the split",
            "If a requested count or size does not fit those jobs, stop before editing",
            "what they asked for",
            "each job with its line range",
            "recommend how to group the jobs",
            "Wait for the owner's decision",
        ):
            with self.subTest(instruction=instruction):
                self.assertIn(instruction, decision)

    def test_alarm_table_has_one_set_of_file_sizes(self):
        sizes = [row.split("|")[1].strip() for row in alarm_guidance().splitlines()
                 if row.startswith("| ") and not row.startswith("| Size |")]
        self.assertEqual(sizes, ["About 300 lines", "400 to 500 lines", "Over 1,000 lines"])

    def test_file_size_sources_and_their_scope(self):
        alarms = alarm_guidance()
        for term in (
            "this standard's choices",
            "file size depends on the product",
            "CISQ recommends a default threshold value of 1000.",
            "10,000 lines too large for a module",
            "1,000 “tolerable”",
            "500 “the right size.”",
            "(https://cwe.mitre.org/data/definitions/1080.html)",
            "(https://docs.racket-lang.org/style/Units_of_Code.html)",
        ):
            with self.subTest(term=term):
                self.assertIn(term, alarms)

    def test_ai_sources_measure_task_tokens(self):
        alarms = alarm_guidance()
        for term in (
            "Li et al. (2025)",
            "code-understanding performance “drops dramatically when the long code length is greater than 32K”",
            "Raju et al. (2026)",
            "successful bug-fixing runs “typically remain under 20k-30k tokens”",
            "Both measure tokens across a task",
            "Neither measured lines in one file or established a file-size limit",
            "(https://arxiv.org/html/2503.04359)",
            "(https://arxiv.org/html/2602.16069v2)",
        ):
            with self.subTest(term=term):
                self.assertIn(term, alarms)
