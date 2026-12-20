"""Check the instructions at their point of use. Exercise real builders separately."""

import test_skill_package as package
from test_instruction_wording import resume_problems, resume_sources, section, words


GUIDE = "references/coverage-and-evidence.md"
HEADING = "### Read first and ask before building"


def guidance():
    return " ".join(section(GUIDE, HEADING).split())


class ReadFirstTests(package.CandidateTestCase):
    def test_readme_explains_the_before_edit_step(self):
        path = package.checked_local_path(package.REPO / "README.md", package.REPO)
        prose = "\n".join(package.markdown_lines(path.read_text(encoding="utf-8")))
        asks = prose.partition("## What it asks of an agent\n")[2].partition("\n## ")[0]
        self.assertIn("- show what you read (§18, §87). before substantial or architectural work, "
                      "the agent quotes a safe line from each source where it can, flags disagreements "
                      "and asks about important decisions still open. tiny fixes skip this step.", words(asks))

    def test_size_and_first_edit_route(self):
        entry = words(section("SKILL.md", "### Before the first edit (§18)"))
        self.assertTrue(entry.startswith(
            "for substantial and architectural work, [read the task first, show what you read "
            f"and ask before building]({GUIDE}#read-first-and-ask-before-building)"))
        self.assertIn("a few lines for one feature. tiny fixes skip this step", entry)
        self.assertIn(HEADING, section(GUIDE, "## §87 "))

    def test_check_saved_progress_when_resuming(self):
        self.assertEqual(resume_problems(resume_sources()), [])

    def test_writer_checks_paths_before_handoff(self):
        path = package.checked_local_path(package.SKILL / "SKILL.md", package.SKILL)
        description = path.read_text(encoding="utf-8").split("---", 2)[1]
        self.assertIn(". Also use when writing a software task for another builder.", description)
        entry = words(section("SKILL.md", "### Before the first edit"))
        self.assertIn("task for another builder? put the reading order first", entry)
        self.assertIn(". give a path the builder can open for each required document "
                      "and check that each path opens before handing over", entry)

    def test_task_file_named_sources_and_discovery(self):
        rule = words(guidance())
        self.assertRegex(rule, r"task comes as a path, read the (?:whole|entire) file from disk before acting")
        self.assertIn("summary or pasted excerpt cannot replace it", rule)
        self.assertIn(". then read every project document the task names, the project's instructions "
                      "and the accepted decisions that apply", rule)
        self.assertIn("task or a named document will not open, stop, name the path and never guess", rule)
        self.assertIn("if no documents are named, find and read", rule)
        self.assertIn(". report where you looked and what you found", rule)

    def test_no_documents_is_bounded_and_preserves_existing_duties(self):
        self.assertIn("“No project documents found where I looked.”", guidance())
        rule = words(guidance())
        self.assertIn("name the places checked. read the task, any readme and the surrounding code", rule)
        self.assertIn("never invent a document, requirement or quote", rule)
        self.assertIn(". for architectural changes or substantial changes that span multiple features "
                      "or subsystems or alter an existing contract, recommend writing down the requirements "
                      "and plan first and wait for the owner. for other substantial changes, "
                      "continue to the questions below.", rule)
        self.assertIn("whole new projects still need the approved documents or explicit exception", rule)
        self.assertIn(". write the map of what the code does today when §86 requires it", rule)
        self.assertIn("in a shared repository ask first before adding a document (§19)", rule)
        self.assertIn("never write requirements, a plan or an accepted decision on your own", rule)

    def test_evidence_privacy_and_conflict_stop(self):
        rule = words(guidance())
        self.assertIn("before the first edit, name each source in the task conversation and quote "
                      "one complete, safe line from each exactly as written. include the task itself "
                      "and code used in place of documents", rule)
        self.assertIn("never expose secrets or private data (§27)", rule)
        self.assertIn("if every line is sensitive, name the source and say why you withheld the quote", rule)
        self.assertIn(". show both sides of every conflict between the task and a document, "
                      "accepted decision or code and stop (§61, §56)", rule)

    def test_material_questions_once(self):
        rule = words(guidance())
        self.assertIn("never ask again for answers in approved documents", rule)
        self.assertIn(". ask the §105 business rule questions here once", rule)
        self.assertIn("task, documents and accepted decisions leave a point open or unclear, "
                      "ask before building if another reasonable answer would change", rule)
        self.assertIn("what users see or can do, what is stored or for how long, security, privacy, "
                      "permissions, cost or an interface people or code rely on", rule)
        self.assertIn(". handle ordinary engineering choices yourself", rule)

    def test_recipient_recommendation_and_no_questions(self):
        rule = words(guidance())
        self.assertIn(". ask the owner what they want. ask the task writer about code facts, "
                      "wrong lines or paths that will not open.", rule)
        self.assertIn(". name the recipient when the owner relays a question", rule)
        self.assertIn(". ask in plain words, one decision per question, with your answer first "
                      "and marked recommendation", rule)
        self.assertIn("if nothing needs asking and all gates are clear, say", rule)
        self.assertIn("“I read it, no questions” and build. Never invent a question.", guidance())

    def test_unattended_limits_and_handoff(self):
        rule = words(guidance())
        self.assertIn(". wait for answers before building. if nobody can answer, proceed only for a "
                      "reversible wording or layout choice within scope that preserves meaning, "
                      "behavior, data, security, privacy, permissions, "
                      "cost and interface contracts", rule)
        self.assertIn(". record the gap, choice and reason in the handoff. stop for every other unanswered", rule)
        self.assertIn("unreadable path, conflict, other stop or missing approval always blocks work", rule)
        completion = words(section("SKILL.md", "## Completion"))
        self.assertIn("an owner's answer before building (owner decision)", completion)
        self.assertIn("a task writer's correction (factual clarification)", completion)
        self.assertIn("a permitted choice first faced while building (builder choice, with its reason)", completion)
        self.assertIn("keeping all required approvals (§30)", completion)
