"""Focused text checks for engineering decisions. Agent behavior is assessed separately."""

# These checks share one prose reader and run the same checks on shipped and frozen
# passages. Keep that comparison together. The example data lives in wording_cases.

from itertools import permutations
from pathlib import Path
import re
import tempfile
from unittest import mock

import test_skill_package as package
import wording_cases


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


def passage(text, marker):
    """The one list item or paragraph that contains marker, as plain lower-case words."""
    blocks, current = [], []
    for line in text.split("\n"):
        starts_item = line.startswith("- ")
        if starts_item or not line.strip():
            if current:
                blocks.append(words(" ".join(current)))
            current = [line] if starts_item else []
        else:
            current.append(line)
    if current:
        blocks.append(words(" ".join(current)))
    found = [block for block in blocks if marker in block]
    if len(found) != 1:
        raise AssertionError(f"Expected one passage containing {marker!r}, found {len(found)}")
    return found[0]


WORD = r"[\w'§/-]+"
A, S, F, L = "affirmed", "stated", "forbidden", "listed"


def seq(*parts, gap=3):
    """The parts in this order, with at most `gap` other words between neighbours."""
    between = rf"\W+(?:{WORD}\W+){{0,{gap}}}?"
    return between.join(f"(?:{part})" for part in parts)


def either_order(first, second, gap=3):
    return f"(?:{seq(first, second, gap=gap)}|{seq(second, first, gap=gap)})"


NEGATION = re.compile(r"\b(?:not|never|no|cannot|without|neither|nor|nobody|nothing|none|"
                      r"skip\w*|ignor\w+|avoid\w*|bypass\w*|omit\w*)\b|n't\b")
NOT_A_DOUBT = re.compile(r"without (?:waiting|delay)|may (?:lag|be behind|fall behind)")
WEAKENER = re.compile(r"\b(?:may|might|optional\w*|sometimes|perhaps|ideally|preferably|try to|tries to)\b")
LIMITER = re.compile(r"\b(?:only (?:while|when|if|where|for|on|during|in)|unless|except|but not|until|"
                     r"as long as|provided that)\b")
SENTENCE_BREAKS = (". ", "; ", ": ")


def affirmed(text, pattern):
    """The action is required as written.

    A negation or a weakening word ("may", "optionally") inside the match, or in the three
    words before it in its sentence, defeats it. So does a limiting condition ("only
    while", "unless") anywhere before it in its sentence or in the four words after it.
    """
    for match in re.finditer(pattern, text):
        start = max(text.rfind(mark, 0, match.start()) for mark in SENTENCE_BREAKS)
        before = text[start + 2 if start >= 0 else 0:match.start()]
        ends = [end for end in (text.find(mark, match.end()) for mark in SENTENCE_BREAKS) if end >= 0]
        after = " ".join(text[match.end():min(ends) if ends else len(text)].split()[:4])
        claim = NOT_A_DOUBT.sub(" ", " ".join(before.split()[-3:] + [match[0]]))
        if not (NEGATION.search(claim) or WEAKENER.search(claim) or LIMITER.search(before + " " + after)):
            return True
    return False


def listed(text, items, joiner, never, positive):
    """One sentence holds every item, in any order, joined by `joiner` and never by `never`.

    With `positive`, a negation anywhere in the stretch that holds the items defeats it.
    """
    for sentence in re.split(r"(?<=\.)\s+", text):
        found = [re.search(item, sentence) for item in items]
        if all(found):
            stretch = sentence[min(match.start() for match in found):max(match.end() for match in found)]
            if (re.search(rf"\b{joiner}\b", stretch) and not re.search(rf"\b{never}\b", stretch)
                    and not (positive and NEGATION.search(stretch))):
                return True
    return False


def unmet(text, outcomes):
    """Names of the outcomes the text does not state.

    affirmed: the action is required, see affirmed(). stated: the wording itself carries
    the "no" or "never", so it is matched as written. forbidden: must not appear at all.
    listed: several conditions that must stay joined by "or" (any one is enough) or by
    "and" (all are needed), in any order.
    """
    problems = []
    for name, kind, pattern in outcomes:
        if kind == A:
            met = affirmed(text, pattern)
        elif kind == S:
            met = re.search(pattern, text) is not None
        elif kind == L:
            met = listed(text, *pattern)
        else:
            met = re.search(pattern, text) is None
        if not met:
            problems.append(name)
    return problems


def one_passage(text, marker):
    try:
        return passage(text, marker), []
    except AssertionError as error:
        return "", [str(error)]


def flexible(text):
    return re.compile(r"\s+".join(re.escape(part) for part in text.split()))


def quoted(text):
    return re.findall(r'"([^"]+)"', text)


OUTAGE_RULE = (
    ("a pause is due at the first outside service", A,
     seq(r"pause", r"due|owed|needed|required", r"first outside service", gap=3)),
    ("any one harm is enough: held-up work, multiplied cost or a delayed person", L,
     ((r"first outside service", r"hold\w* up other work", r"multipl\w+ cost", r"delay\w*"),
      "or", "and", True)),
    ("repeated failures stop new calls", A,
     seq(r"repeated failures|fails repeatedly|keeps failing", r"stop (?:sending|making) new calls", gap=2)),
    ("the stop lasts a short time", A,
     seq(r"stop (?:sending|making) new calls", r"short time|short period|little while", gap=6)),
    ("callers get the agreed answer at once", A,
     seq(r"\b(?:give|return|send)s?\b", r"agreed answer",
         r"at once|immediately|promptly|without waiting|without delay", gap=4)),
    ("the answer never reports unconfirmed work as done", S,
     seq(r"never|must not|does not|may not", r"(?:report|claim|say|state|show)s?",
         r"done|successful|succeeded|complete|completed",
         r"(?:has not|hasn't|not) confirmed|unconfirmed", gap=6)),
    ("no reply in time is a failure", S,
     seq(r"no (?:reply|answer|response) in time|timeouts?|timing out",
         r"(?:is|are|counts? as) (?:a )?failures?", gap=1)),
    ("an error reply saying the service is unavailable is a failure", S,
     seq(r"so (?:is|are|does)", r"error (?:reply|response|answer)", r"unavailable", gap=6) + "|" +
     seq(r"error (?:reply|response|answer)", r"unavailable",
         r"(?:is|are|counts? as) (?:also )?(?:a )?failures?", gap=6)),
    ("a valid business refusal is not an outage", S,
     seq(r"refusal|declined card", r"never counts?|does not count|doesn't count|is not counted",
         r"down|outage|failure|unavailable", gap=8)),
    ("one trial call is let through", A,
     seq(r"\b(?:let|allow|send)s?\b", r"(?:one|a single|a limited) trial", gap=1)),
    ("a successful trial restores normal calls", A, seq(r"succe\w+", r"(?:restor|resum)\w+", gap=2)),
    ("a failed trial pauses again", A,
     seq(r"fail\w*", r"another pause|a new pause|pauses? (?:calls )?again|renews? the pause", gap=3)),
    ("the owner decides answers that change money, access or data", A,
     either_order(seq(r"owner", r"decides?|chooses?|picks?", gap=1),
                  seq(r"money", r"access", r"data", gap=2), gap=6)),
    ("the exception needs all three: delays nobody, holds up no other work, multiplies no cost", L,
     ((r"occasional call", r"delays? (?:nobody|no one)", r"(?:holds? up|blocks?) no other work",
       r"(?:multipl\w+|adds?) no (?:extra |added )?cost"), "and", "or", False)),
    ("a harmless occasional call keeps only the timeout and retry rule", S,
     seq(r"occasional call", r"needs? only", r"timeout", r"retry", gap=14)),
    ("the test holds the service down", A, seq(r"test", r"service", r"(?:held|kept) down", gap=3)),
    ("the test: new requests get the answer promptly", A,
     seq(r"new (?:requests|callers|checkouts)", r"get|receive|are given", r"answer",
         r"promptly|at once|immediately|without waiting|without delay", gap=2)),
    ("the test: calls to the service stop", S, r"calls to it stop|no calls? reach(?:es)? it|it stops calling"),
    ("the test: an unrelated healthy action still works", A,
     seq(r"unrelated", r"still works|keeps working|stays working", gap=3)),
)

OUTAGE_BOUNDARY = (
    ("the boundary rule owes a pause only where §67 says an outage does harm", S,
     seq(r"pause", r"(?:due|owed|needed|required) only (?:where|when|if)", r"§67", r"harm", gap=6)),
)

SAVE = r"\b(?:sav(?:e|es|ed|ing)|records?|stores?|writes?)\b"

RECOVERY_RULE = (
    ("a recovery path is due at the first action that changes two places that save separately", A,
     seq(r"recovery path", r"due|owed|needed|required", r"first business action", r"two places",
         r"sav\w+ separately", gap=4)),
    ("only when a one-sided result would break a promise", S,
     seq(r"when|if|where", r"one side only|only one side|one-sided result", r"break\w* a promise", gap=3)),
    ("the attempt is saved before the outside step starts", A,
     seq(r"before", r"outside (?:step|call|action)", r"starts?", SAVE, r"attempt\w*", gap=5)
     + "|" +
     seq(SAVE, r"attempt\w*", r"before", r"outside (?:step|call|action)", r"starts?", gap=5)),
    ("a reference is saved with the attempt", A, seq(r"attempt\w*", r"reference", gap=8)),
    ("the reference belongs to one attempt", A,
     seq(r"reference", r"belongs to this one attempt|unique to (?:this|each|that) attempt|"
                       r"for this attempt only", gap=3)),
    ("no reference is shared between attempts", F,
     r"(?:used|shared|the same) (?:for|by|across|between) (?:every|all|each)"),
    ("the other side can be asked about the reference", A,
     seq(r"other side", r"can be (?:asked|queried|looked up|checked)", gap=1)),
    ("a reference rebuilt from saved data also serves", A,
     seq(r"reference", r"rebuilt|reconstructed|derived", r"already saved",
         r"serves too|also serves|works too|also works|is (?:also )?enough", gap=5)),
    ("the other side can succeed just before the app stops", A,
     seq(r"other side", r"can succeed",
         r"before the app stops|before it stops|before a crash|before the app crashes", gap=2)),
    ("after a restart the reference is used to find out what happened", A,
     seq(r"after (?:a |the )?restart\w*|on restart", r"reference", r"find out|check|learn|ask|look up", gap=5)),
    ("the app never guesses", S, r"(?:never|does not|doesn't|must not) guess\w*|no guessing"),
    ("the effect is never caused a second time", S,
     seq(r"never|must not|does not", r"causes? the effect", r"a second time|twice|again", gap=1) + "|" +
     seq(r"effect", r"never caused", r"twice|a second time|again", gap=1)),
    ("the owner decides: finish it, undo it or hand it to a person", A,
     seq(r"(?:decide|agree)\w*", r"owner", r"finish", r"undo", r"hand\w* it to a person|a person", gap=6)),
    ("an undo can fail", S, seq(r"undo|refund", r"(?:can|may|might) fail", gap=4)),
    ("an unfinished case stays visible", A,
     seq(r"unfinished case|unresolved case|pending case",
         r"stays? visible|remains? visible|is kept visible", gap=0)),
    ("a named person or role owns resolving it", A,
     r"named owner|" +
     seq(r"named (?:person or role|person|role)",
         r"(?:owns?|is responsible for|is accountable for|answers for) (?:resolving|settling|closing|fixing) it",
         gap=1)),
    ("an unfinished case is never dropped silently", S,
     r"never (?:dropped silently|silently dropped|lost silently|silently lost)|"
     r"not (?:dropped silently|silently dropped)"),
    ("writes in one transaction are exempt", S,
     either_order(r"(?:share|in|within|inside|use) (?:one|a single|the same) transaction",
                  r"none of this|unnecessary|not needed|not required|exempt", gap=4)),
    ("the test: the outside step succeeds and its reply is lost", A,
     seq(r"test", r"outside (?:step|call|action)", r"succeed",
         r"los\w+ its reply|reply is lost|ha(?:ve|s) its reply lost", gap=3)),
    ("the test: a restart, then a later step fails", A, seq(r"restart", r"later step fail", gap=4)),
    ("the proof: the original action is found again", A,
     seq(r"original (?:action|attempt)", r"(?:was|is) (?:found|identified)", gap=0)),
    ("the proof: one intended effect", A,
     r"one intended effect|exactly one effect|a single (?:intended )?effect"),
    ("the proof: the agreed outcome or an owned pending case", A,
     seq(r"agreed outcome", r"or", r"pending case", r"owner", gap=3)),
)

OUTGOING_RULE = (
    ("a saved change promises a later message or effect", A,
     seq(r"saved change|committed change", r"promises", r"later (?:message|effect)", gap=2)),
    ("what is owed survives exactly when the change does", A,
     seq(r"what is owed", r"surviv\w+", r"(?:when|whenever) the change does", gap=2)),
    ("after a commit it can be found following a stop", A,
     seq(r"after (?:a |the )?commit|once committed", r"can (?:still )?be (?:found|recovered)",
         r"(?:following|after) a (?:stop|crash|restart)", gap=2)),
    ("an abandoned change owes and sends nothing", S,
     seq(r"(?:abandoned|aborted|rolled-back) change",
         r"nothing is owed or sent|sends nothing|nothing is sent", gap=1)),
    ("the same transaction is the simple way", A,
     either_order(r"same transaction", r"(?:simple|simplest|easy|easiest|usual) way|(?:one|an) example",
                  gap=10)),
    ("one write or one statement is not required", F,
     seq(r"same (?:write|statement|transaction)", r"is required|must be used|only way", gap=5)),
    ("the existing store holds it without a queue service", S,
     seq(r"existing store", r"can hold it",
         r"(?:with no|without a|without any) (?:separate )?queue service", gap=1)),
    ("an existing list of committed changes is used, not duplicated", S,
     seq(r"already (?:keeps|has)", r"(?:list|feed|log) of (?:its )?committed changes", r"can deliver from",
         r"needs no second|does not add a second|adds no second|without a second", gap=3)),
    ("a job delivers after the commit", A,
     seq(r"job", r"delivers?", r"afterwards|after (?:the |a |each )?commit|later", gap=1) + "|" +
     seq(r"job", r"then", r"delivers?", gap=0) + "|" +
     seq(r"afterwards|after (?:the |a |each )?commit|later|then", r"job", r"delivers?", gap=1)),
    ("delivery never comes before the commit", F, seq(r"job", r"delivers?", r"before\w*", gap=4)),
    ("the job retries safely", A,
     seq(r"job", r"retr(?:y|ies) safely|safely retr(?:y|ies)|safe retries", gap=6)),
    ("one receiver's success does not settle another's", S,
     r"one receiver's success (?:does not|never|doesn't) settles? (?:another's|the others|another)|"
     r"(?:delivery|success) (?:to|for) one receiver leaves (?:the )?other receivers' deliver\w+ "
     r"(?:outstanding|owed|pending)"),
    ("nobody is marked done because another succeeded", F,
     seq(r"\b(?:all|every\w*)\b", r"done|complete|settled", r"(?:first|one) success", gap=4)),
    ("a best-effort signal nobody was promised is exempt", S,
     seq(r"best-effort", r"(?:nobody|no one) was promised|not promised",
         r"needs? none of this|is exempt", gap=8)),
)

READ_COPY_RULE = (
    ("further answers are due at the first separately stored copy updated after the write", A,
     seq(r"due", r"first copy of business data",
         r"(?:stored|kept) apart from its record|stored separately from its record",
         r"updated after the write|updated afterwards|updated later", gap=3)),
    ("only when its delay or loss can change what a person sees or does", S,
     seq(r"when|if|where", r"delay or loss|loss or delay",
         r"can change what a person sees or does|changes what a person sees or does", gap=2)),
    ("the record that holds the truth is named", A,
     r"name\w* the record that holds the truth|name\w* the authoritative record|name\w* the source of truth"),
    ("the allowed lag is named", S,
     seq(r"how (?:far|long|much)", r"copy", r"may (?:lag|be behind|fall behind)|can (?:lag|fall behind)",
         gap=1)),
    ("what the person sees after a write is decided", A,
     seq(r"what the person (?:sees|is shown|is told)",
         r"after a write|after the write|after writing|after saving", gap=1)),
    ("what the person is told agrees with the record", A, r"\b(?:agrees with|matches|is true to) the record"),
    ("a new order does not seem missing", S,
     r"new order (?:must not|must never|should not|should never|never|does not) (?:seem|appear|look) missing"),
    ("a consequential write is checked against the record", A,
     seq(r"(?:check|verif|validat)\w*", r"write", r"against the record", gap=3)),
    ("a consequential write is never checked against the copy", S, r"(?:never|not) against the copy"),
    ("the copy can be rebuilt or caught up from the record", A,
     seq(r"rebuilt|rebuild|caught up|catch up", r"from the record", gap=3)),
    ("a tested command or a tested automatic catch-up is the way back", A,
     seq(r"(?<!un)tested command", r"or", r"(?<!un)tested automatic catch-up", gap=2)),
    ("the copy obeys the record's access rules", A,
     seq(r"\b(?:obeys?|follows?|keeps?|applies|respects?|honou?rs?|uses?)", r"the same access rules",
         r"as the record", gap=0) + "|" +
     r"record's (?:own )?access rules (?:also )?apply to (?:it|the copy)|"
     r"(?:copy|it) and (?:its|the) record have the same access rules"),
    ("a repeated update leaves no duplicate", S,
     seq(r"repeating an update|the same update twice|replaying an update|an update twice",
         r"(?:leaves?|creates?|makes?) (?:no duplicate|just one copy|only one copy|a single copy)", gap=0)),
    ("a direct query of current records is exempt", S,
     seq(r"read\w* current records directly", r"is not a copy", r"none of this", gap=2)),
    ("a copy kept for speed is measured first", A,
     seq(r"copy (?:kept |made |added |wanted )?for (?:speed|performance)",
         r"(?:earned by|needs|requires|justified by) (?:a )?measur\w+", gap=1)),
    ("not every copy needs a measurement", F, seq(r"\b(?:every|all|any) cop(?:y|ies)\b", r"measur\w+", gap=4)),
    ("a copy for another approved reason needs no speed measurement", S,
     seq(r"approved reason", r"offline",
         r"needs? no (?:speed )?measurement|is not measured|without (?:a )?(?:speed )?measurement", gap=6)),
)


def claims_unconfirmed_success(example):
    denied = re.sub(r"\b(?:not|never)\s+(?:yet\s+)?\w+", " ", example)
    return re.search(r"\b(?:completed?|succeeded|successful|paid|approved|confirmed|done|went through)\b",
                     denied) is not None


def contradicts_the_record(example):
    return re.search(r"\b(?:cancel\w*|buy (?:it )?again|order (?:it )?again|lost|failed)\b", example) is not None


def outage_sources():
    return {"rule": section("references/backend.md", "## §67 "),
            "boundary": section("references/platform-services.md", "## §98 ")}


def outage_problems(sources):
    pause, problems = one_passage(sources["rule"], "a pause is due")
    problems += unmet(pause, OUTAGE_RULE)
    problems += [f"a fallback example claims an unconfirmed result: {example}"
                 for example in quoted(pause) if claims_unconfirmed_success(example)]
    boundary, missing = one_passage(sources["boundary"], "each outside system sits behind one boundary")
    problems += missing + unmet(boundary, OUTAGE_BOUNDARY)
    if boundary.count("pause") != 1:
        problems.append("the boundary rule mentions the pause more than once or not at all")
    return problems


def recovery_sources():
    return {"rule": section("references/backend.md", "## §67 ")}


def recovery_problems(sources):
    recovery, problems = one_passage(sources["rule"], "a recovery path is due")
    return problems + unmet(recovery, RECOVERY_RULE)


def outgoing_sources():
    return {"rule": section("references/platform-services.md", "## §98 ")}


def outgoing_problems(sources):
    owed, problems = one_passage(sources["rule"], "promises a later message or effect")
    return problems + unmet(owed, OUTGOING_RULE)


def read_copy_sources():
    layout = package.checked_local_path(package.SKILL / "references/layout-map.md", package.SKILL)
    return {"rule": section("references/data-state-and-runtime.md", "## §13 "),
            "layout": layout.read_text(encoding="utf-8")}


def read_copy_problems(sources):
    copy, problems = one_passage(sources["rule"], "further answers are due")
    problems += unmet(copy, READ_COPY_RULE)
    problems += [f"an example tells the person what the record does not say: {example}"
                 for example in quoted(copy) if contradicts_the_record(example)]
    rows = [words(line) for line in sources["layout"].splitlines() if "application/queries" in line]
    if len(rows) != 1:
        problems.append("the layout map needs exactly one commands/queries row")
    elif not (re.search(r"when reads and writes stop looking alike", rows[0])
              and re.search(r"cop(?:y|ies)", rows[0]) and "§13" in rows[0]):
        problems.append("the commands/queries row no longer points a stored read copy to §13")
    return problems


def gate_proof_sources():
    architecture = "references/architecture-and-boundaries.md"
    return {"rule": section("references/team-and-lifecycle.md", "## §75 "),
            "§9": section(architecture, "## §9 "), "§38": section(architecture, "## §38 ")}


def gate_proof_problems(sources):
    rule = words(sources["rule"])
    problems = []
    # Start at the end of the preceding instruction in each section. A conflicting
    # addition just before the new wording must not disappear from the check.
    _, marker, proof = rule.partition("recorded in the change. - when you add or materially change an automated check ")
    if not marker:
        problems.append("§75 needs proof when adding or materially changing an automated check")
    else:
        # Match whole sentences once each, allowing the four outcomes in any order.
        sentences = re.sub(r"\bno (files scanned|tests selected)", r"zero \1", proof).split(". ")
        for duty in (
            "that can block a merge, release or delivery, prove once that it works, whether it runs locally or in ci",
            "examples include architecture or dependency rules, custom lint rules, configured "
            "secret or pattern scans, test filters and coverage or speed thresholds",
            "keep the proof in the project's own tests where practical",
            "for checks the project writes or tunes, show four outcomes",
            "a planted violation makes the check fail and name the expected reason",
            "permitted code passes",
            "if the check cannot run or read its target (missing tool, broken settings or "
            'unreadable input), it reports failure or "could not check", never a pass',
            "an empty scan (zero files scanned or zero tests selected) never counts as a pass",
            "plant the violation in synthetic data and point the check directly at it",
            "use an obviously fake value for a planted secret",
            "never use a blanket suppression or allow-list over real code to hide the violation",
            "for a standard tool on normal settings, show only that it ran on the project's "
            "real files, using a non-zero count or the files it reports",
            "no blocking automated check means no proof is due.",
        ):
            if duty in sentences:
                sentences.remove(duty)
            else:
                problems.append("§75 missing: " + duty)
        if sentences:
            problems.append("check additional gate instructions for conflicts")
    for rule_id, anchor, boundary in (
        ("§9", "intentional and understandable. ", "dependency direction"),
        ("§38", "the boundary is wrong or missing. ", "the module boundary"),
    ):
        pointer = (f"if an automated check guards {boundary}, follow the "
                   "[proof requirements in §75](team-and-lifecycle.md#75-ci-quality-gates).")
        if words(sources[rule_id]).partition(anchor)[2] != pointer:
            problems.append(f"{rule_id} needs the conditional proof link to §75")
    return problems


def it_document_sources():
    return {"rule": section("references/coverage-and-evidence.md", "## §87 ")}


def it_document_problems(sources):
    rule = words(sources["rule"])
    problems = []
    for duty, pattern in (
        ("read the IT document between PRD and TRD", r"when project-docs documents exist, read the "
         r"relevant approved prd, (?:approved )?it document, trd, design\.md, data, security and plan\."),
        ("follow approved IT limits", r"(?:follow|respect) the approved it document['’]s limits, "
         r"including those on tools, browsers, hosting and deployment\."),
        ("no IT document needed when absent", r"(?:a project (?:without an|with no) it document "
         r"needs none|no it document is required)\."),
        ("TBDs and pending IT requests give no approval", r"follow their approval, tbd and progress "
         r"rules: a draft, an unresolved decision or a request it has yet to deliver is not approval;"),
    ):
        rule, count = re.subn(r"(?:^|(?<=\. ))" + pattern, ".", rule)
        if count != 1:
            problems.append(duty)
    # A second instruction can reverse a duty even if the original sentence survives.
    extra = r"\b(?:it documents?|tbds?|(?:pending|waiting|outstanding|it) requests?|request it)\b"
    if not problems and re.search(extra, rule):
        problems.append("check additional IT instructions for conflicts")
    return problems


def resume_sources():
    return {"entry": section("SKILL.md", "### Before the first edit (§18)"),
            "rule": section("references/coverage-and-evidence.md", "### Read first and ask before building")}


def resume_problems(sources):
    # Compare both sections so a second instruction cannot undo the rule from
    # another paragraph. Preserve the alternatives already tested for §18.
    reference = wording_cases.REFERENCE["resume"]
    problems = []
    entry = " ".join(sources["entry"].split()).replace(
        "review the scripts, wrappers and hooks", "inspect the scripts, wrappers and hooks")
    if entry != " ".join(reference["entry"].split()):
        problems.append("§18 needs the resume link and the existing first-edit duties")

    def parts(text):
        # Rewrapping is fine, but Resume must stay one paragraph of its own.
        blocks = re.split(r"\n\s*\n", text.strip())
        text = "\n\n".join(" ".join(block.split()) for block in blocks)
        text = text.replace("read the entire file", "read the whole file")
        text = text.replace("project check out,", "project checkout,")
        before, _, rest = text.partition(" check five things. ")
        checks, _, after = rest.partition(". If all five match, ")
        # Only the five complete checks may move. Keep duplicates visible.
        return before, sorted(checks.split(". ")), after

    if "**Resume.**" not in sources["rule"]:
        problems.append("§87 needs the Resume paragraph")
    else:
        labels = ("reading before resuming", "the five resume checks", "acting on saved progress")
        for label, actual, expected in zip(labels, parts(sources["rule"]), parts(reference["rule"])):
            if actual != expected:
                problems.append("§87 missing or changed instructions for " + label)
    return problems


def version_in_use_sources():
    return {"rule": section("references/repository-and-delivery.md", "## §47 ")}


def version_in_use_problems(sources):
    # Order within a list is immaterial. Keep the joiner and the order of the
    # source groups, so maintainer guidance cannot replace the project check.
    rule = words(sources["rule"]).replace("lock file", "lockfile")
    rule = re.sub(r", (and|or) ", r" \1 ", rule)
    for joiner, items in (
        ("or", ("library", "framework", "outside api", "command-line tool", "service")),
        ("or", ("the lockfile", "the installed package", "the api version the project calls")),
        ("and", ("code", "tests", "documents")),
        ("or", ("documentation", "changelog", "release notes")),
        ("or", ("documentation", "types", "source")),
        ("or", ("network access", "a tool", "a dependency")),
        ("and", ("documentation", "package readmes", "issue threads", "web pages")),
    ):
        canonical = ", ".join(items[:-1]) + f" {joiner} {items[-1]}"
        for order in permutations(items):
            variant = ", ".join(order[:-1]) + f" {joiner} {order[-1]}"
            if variant in rule:
                rule = rule.replace(variant, canonical)
                break

    # A conflicting instruction can also precede the original questions.
    expected = words(wording_cases.REFERENCE["version in use"]["rule"])
    if rule == expected:
        return []
    if "check how a library" not in rule:
        return ["§47 needs guidance on checking the version in use"]
    sentences = rule.split(". ")
    for sentence in expected.split(". "):
        if sentence not in sentences:
            return ["§47 missing or changed: " + sentence]
    return ["§47 check for additional or reordered instructions about the version in use"]


def copy_effect_sources():
    return {"rule": section("references/team-and-lifecycle.md", "## §79 "),
            "restore": section("references/coverage-and-evidence.md", "## §89 ")}


def copy_effect_problems(sources):
    reference = wording_cases.REFERENCE["test copy"]
    problems = []

    def parts(text):
        # Compare the whole section so a second instruction cannot undo the rule.
        # Sort only the effects. Preserve duplicates and require the final "and".
        rule = words(text)
        for alternative, original in (
            ("queued or scheduled jobs", "scheduled or queued jobs"),
            ("tables or queues", "queues or tables"),
            ("of every kind", "of each kind"),
            ("verify each is blocked", "confirm each is blocked"),
            ("cannot send anything outside", "can send nothing outside"),
            ("needs no additional checks", "needs no extra checks"),
            ("start the restored system with sending disabled", "start the restored system with sending off"),
            ("charged or sent", "sent or charged"),
        ):
            rule = rule.replace(alternative, original)
        before, _, rest = rule.partition(" cover ")
        effects, _, after = rest.partition(". include ")
        # Email and other messages may be grouped, including as the last item.
        effects = re.sub(r",? and email and other messages$", ", email and other messages", effects)
        others, _, last = effects.rpartition(" and ")
        others = others.replace("email and other messages", "email, other messages")
        return before, sorted(others.removesuffix(",").split(", ") + [last]), after

    labels = ("the trigger and default block or redirection", "the kinds of outgoing effects",
              "pending work, proof, exemption, test data and real recovery")
    for label, actual, expected in zip(labels, parts(sources["rule"]), parts(reference["rule"])):
        if actual != expected:
            problems.append("§79 missing or changed instructions for " + label)

    # Preserve the alternatives in test_recovery_proof_matches_the_promised_loss.
    restore = words(sources["restore"])
    for alternative, original in (
        ("may be enough", "can be enough"),
        ("with the usual runtime permissions", "using the usual runtime permissions"),
        ("inspect meaningful restored data", "read meaningful restored data"),
        ("run an application operation", "perform an application operation"),
        ("run a failure control", "try a failure control"),
    ):
        restore = restore.replace(alternative, original)
    if restore != words(reference["restore"]):
        problems.append("§89 needs the pre-start link to §79 and the existing recovery duties")
    return problems


FAMILIES = {
    "test copy": (copy_effect_sources, copy_effect_problems),
    "resume": (resume_sources, resume_problems),
    "version in use": (version_in_use_sources, version_in_use_problems),
    "gate proof": (gate_proof_sources, gate_proof_problems),
    "IT document": (it_document_sources, it_document_problems),
    "outage": (outage_sources, outage_problems),
    "recovery": (recovery_sources, recovery_problems),
    "outgoing": (outgoing_sources, outgoing_problems),
    "read copy": (read_copy_sources, read_copy_problems),
}


class DecisionWordingTests(package.CandidateTestCase):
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

    def test_copies_cannot_send_real_effects(self):
        self.assertEqual(copy_effect_problems(copy_effect_sources()), [])

    def test_recovery_proof_matches_the_promised_loss(self):
        recovery = words(section("references/coverage-and-evidence.md", "## §89 "))
        self.assertRegex(recovery, r"for local rollback, a copy beside the data (?:can|may) be enough")
        self.assertRegex(recovery, r"if the promise covers loss [^.]*keep a copy somewhere that survives that loss")
        self.assertRegex(recovery, r"restore from the surviving copy (?:using|with) the usual runtime permissions")
        self.assertRegex(recovery, r"(?:read|inspect) meaningful restored data or (?:perform|run) an application operation")
        self.assertRegex(recovery, r"(?:try|run) a failure control so failed/unusable recovery cannot look successful")

    def test_sustained_outage_pauses_calls_with_a_trial_and_an_exception(self):
        self.assertEqual(outage_problems(outage_sources()), [])

    def test_two_place_action_has_a_recovery_path_and_a_transaction_exception(self):
        self.assertEqual(recovery_problems(recovery_sources()), [])

    def test_promised_outgoing_effect_survives_exactly_when_the_change_does(self):
        self.assertEqual(outgoing_problems(outgoing_sources()), [])

    def test_separately_kept_copy_names_its_record_delay_and_way_back(self):
        self.assertEqual(read_copy_problems(read_copy_sources()), [])

    def test_check_the_version_in_use(self):
        self.assertEqual(version_in_use_problems(version_in_use_sources()), [])

    def test_proof_for_new_or_materially_changed_blocking_checks(self):
        self.assertEqual(gate_proof_problems(gate_proof_sources()), [])

    def test_read_the_it_document_when_present(self):
        self.assertEqual(it_document_problems(it_document_sources()), [])

    def test_private_stream_rechecks_open_subscribers(self):
        stream = words(section("references/platform-services.md", "## §94 "))
        self.assertRegex(stream, seq(r"private feed", r"open", r"two authorized subscriptions"))
        self.assertTrue(affirmed(stream, seq(r"remove|withdraw|revoke", r"subscriber's access", r"both are open")))
        self.assertRegex(stream, seq(r"once|after|as soon as", r"revocation", r"or", r"permission change",
                                     r"takes effect", r"product's policy"))
        self.assertTrue(affirmed(stream, seq(r"publish|send", r"private update")))
        removed = r"(?:removed subscriber|subscriber who lost access|subscriber whose access was removed)"
        receives_nothing = r"(?:receives|gets)(?= (?:nothing|no update)\b)"
        # "Nothing" is the required outcome here. Match the whole outcome-first
        # sentence so a condition or a weakening word cannot qualify the claim.
        nothing_delivered = rf"(?:^|(?<=\. ))nothing (?:is delivered to|reaches) the {removed}(?=\.|$)"
        self.assertTrue(affirmed(stream, seq(removed, receives_nothing)) or re.search(nothing_delivered, stream))
        self.assertTrue(affirmed(stream, seq(r"authorized subscriber", r"(?:receives|gets)", r"update")))
        self.assertRegex(stream, seq(r"public-only feed", r"skips|needs no", r"check"))

    def test_private_model_request_matches_approved_disclosure(self):
        context = words(section("references/trees/ai-service.md", "## Stage 1"))
        self.assertRegex(context, seq(r"private context", r"leave|exit", r"product"))
        send_only = r"(?:send|include)(?: the provider)? only the (?:records and fields|fields and records)"
        approval = r"(?:that were )?approved for (?:that|this|the specified|the approved) (?:recipient and purpose|purpose and recipient)"
        self.assertTrue(affirmed(context, rf"{send_only} {approval}"))
        self.assertTrue(affirmed(context, seq(r"check|verify", r"destination|purpose")))
        self.assertTrue(listed(context, (r"destination", r"purpose", r"data-handling settings"),
                               "and", "or", True))
        self.assertTrue(affirmed(context, seq(r"data-handling settings", r"against the approval", r"before sending")))
        self.assertTrue(affirmed(context, seq(r"inspect|examine|check", r"assembled request", r"synthetic (?:record|data)")))
        self.assertTrue(affirmed(context, seq(r"allowed field", r"present|included")))
        self.assertTrue(affirmed(context, seq(r"excluded field", r"(?:must be|is)(?= (?:absent|omitted)\b)")))
        self.assertRegex(context, seq(r"sends no private context", r"skips", r"check"))

    def test_payment_unlock_requires_expected_settlement(self):
        payment = words(section("references/platform-services.md", "## §97 "))
        audit = words(section("references/platform-services.md", "## §100 "))
        self.assertRegex(payment, seq(r"payment unlocks", r"fulfilment or access"))
        self.assertTrue(affirmed(payment, seq(r"compare|match", r"verified confirmation", r"server's expected")))
        self.assertTrue(listed(payment, (r"expected", r"\border\b", r"\bamount\b", r"\bcurrency\b"),
                               "and", "or", True))
        self.assertTrue(affirmed(payment, seq(r"require", r"qualifying provider status")))
        self.assertTrue(affirmed(payment, seq(r"apply|follow", r"agreed policy", r"partial payments")))
        self.assertTrue(affirmed(payment, seq(r"full match", r"unlocks|releases", r"order")))
        self.assertTrue(affirmed(payment, seq(r"below the required amount", r"leaves it locked|keeps it locked")))
        self.assertRegex(payment, seq(r"only records payments", r"skips", r"unlock check"))
        self.assertTrue(affirmed(audit, seq(r"apply|follow", r"settlement rule", r"§97", r"before marking")))

    def test_reverse_delivery_preserves_authoritative_state(self):
        hooks = words(section("references/platform-services.md", "## §98 "))
        self.assertRegex(hooks, seq(r"distinct events", r"update", r"same business state"))
        self.assertTrue(affirmed(hooks, seq(r"establish|determine", r"authoritative state")))
        self.assertTrue(affirmed(hooks, seq(r"deliver", r"two (?:different|distinct) events", r"reverse order")))
        self.assertTrue(affirmed(hooks, seq(r"cancellation", r"before", r"older activation")))
        self.assertTrue(affirmed(hooks, seq(r"subscription", r"stays cancelled|remains cancelled")))
        self.assertRegex(hooks, seq(r"independent events", r"need no", r"ordering rule"))
        self.assertTrue(affirmed(hooks, seq(r"same event id", r"processed once", r"across restarts")))

    def test_model_boundary_distinguishes_hosted_secret_and_offline(self):
        model = words(section("references/trees/ai-service.md", "## Stage 1"))
        self.assertRegex(model, seq(r"hosted model", r"needs|requires", r"project secret"))
        self.assertTrue(affirmed(model, seq(r"keep", r"key", r"on the server")))
        self.assertTrue(affirmed(model, seq(r"browser client", r"calls|uses", r"backend proxy")))
        self.assertRegex(model, seq(r"provider key", r"stays out of", r"browser assets and requests"))
        self.assertRegex(model, seq(r"bundled browser model", r"needs no project key"))
        self.assertTrue(affirmed(model, r"\brun locally(?= without (?:a backend|a server)\b)"))
        self.assertTrue(affirmed(model, seq(r"test|check", r"offline operation", r"network disconnected")))

    def test_unknown_upload_length_is_limited_during_read(self):
        upload = words(section("references/platform-services.md", "## §95 "))
        self.assertTrue(affirmed(upload, seq(r"set", r"upload limit", r"before reading")))
        self.assertTrue(affirmed(upload, seq(r"enforce", r"bytes actually read")))
        self.assertRegex(upload, seq(r"stack's enforced limit", r"is enough|suffices"))
        self.assertRegex(upload, seq(r"no trustworthy length", r"advance", r"try", r"small valid upload"))
        self.assertTrue(affirmed(upload, seq(r"accept|allow", r"small upload")))
        self.assertTrue(affirmed(upload, seq(r"stop|halt", r"oversized read", r"at the limit")))
        self.assertTrue(affirmed(upload, seq(r"memory and storage|storage and memory", r"bounded|limited")))
        self.assertRegex(upload, seq(r"only generate files", r"skip", r"upload check"))

    def test_untested_move_compares_original_behavior(self):
        rule = words(section("references/review-and-completion.md", "## §54 "))
        scope = re.search(r"(?:no tests|untested|lacks? tests)[,:.] (.+)", rule)
        self.assertIsNotNone(scope, "Missing the instructions for a move without tests")
        self.assertTrue(affirmed(scope[1], seq(r"use|exercise|run", r"original (?:entrypoint|entry point)",
                                           r"before", r"first move")))
        self.assertTrue(affirmed(rule, r"\bsafe (?:representative|typical) input"))
        self.assertTrue(affirmed(rule, seq(r"record|capture|save", r"meaningful (?:result|output)")))
        self.assertRegex(rule, r"(?:small tool|small project)[^.]*one repeatable (?:command|check)")
        self.assertTrue(affirmed(rule, seq(r"after the move", r"repeat|rerun", r"same input", gap=5)))
        self.assertTrue(affirmed(rule, seq(r"compare", r"result|output", r"original|baseline")))
        self.assertRegex(rule, r"cannot (?:capture|obtain|establish) (?:that |the )?baseline")
        self.assertRegex(rule, seq(r"name|identify", r"move", r"lacks proof|cannot be verified"))
        self.assertRegex(rule, r"\b(?:and |then )(?:pause|defer) (?:it|that move)\b")

    def test_layout_summary_requires_each_earned_trigger(self):
        intro = section("references/layout-map.md", "## Know the project first")
        ordinary = words(intro)
        self.assertRegex(ordinary, seq(r"first table", r"can (?:stay|remain)", r"one app"))
        triggers = {
            "apps/": r"(?:requires|needs) (?:a second|multiple) deployables?",
            "data/migrations/": seq(r"table|schema", r"already shipped|previously released", r"changes"),
            "tests/contract/": r"(?:owns|controls) both (?:sides|ends)",
        }
        for folder, condition in triggers.items():
            with self.subTest(folder=folder):
                rule = passage(intro, "`" + folder + "`")
                self.assertTrue(affirmed(rule, condition), rule)

    def test_each_feature_uses_its_project_ownership_rule(self):
        home = words(section("references/layout-map.md", "## The one rule"))
        self.assertTrue(affirmed(home, seq(r"keep", r"used by one app|only one app uses",
                                           r"inside that app|in that app", gap=4)))
        self.assertTrue(affirmed(home, seq(r"second app", r"needs|uses", r"same feature",
                                           r"(?:one|a single) shared implementation", gap=5)))
        self.assertRegex(home, r"one-file tool[^.]*can keep it in that file")
        self.assertTrue(affirmed(home, seq(r"choose|adopt|use", r"one convention|a single convention",
                                           r"shared features")))
        self.assertRegex(home, r"`features/<feature>/`\s+or (?:a package under )?`packages/`")
        self.assertTrue(affirmed(home, seq(r"past the kit", r"record|document", r"rule",
                                           r"docs/architecture/boundaries\.md")))

        # Both shorter routes must apply that decision to each feature.
        target = "#the-one-rule-that-makes-the-map-usable"
        for text, link in (
            (section("references/layout-map.md", "## What this never does"), target),
            (section("references/trees/webapp.md", "## Stage 2"), "../layout-map.md" + target),
        ):
            with self.subTest(link=link):
                self.assertIn("](" + link + ")", text)
                self.assertRegex(words(text), r"(?:each|every) (?:later )?feature")
                self.assertNotRegex(words(text), r"every (?:later )?feature follows (?:it|the first)")

    def test_job_rerun_routes_to_occurrence_enforcement(self):
        guide = words(section("references/trees/data-pipeline.md", "## Stage 2"))
        self.assertRegex(guide, r"neither duplicate[^.]*nor corrupt")
        self.assertRegex(guide, r"\[§93[^\]]*\]\(\.\./platform-services\.md#93-[^)]+\)")
        destination = words(section("references/platform-services.md", "## §93 "))
        self.assertRegex(destination, seq(r"scheduled occurrence", r"intended effect", r"once", gap=5))
        self.assertRegex(destination, seq(r"two copies|duplicate starts", r"start it|after the first", gap=1))
        # The migration row is inside the Stage 4 tree, outside the prose read by section().
        path = package.checked_local_path(package.SKILL / "references/trees/data-pipeline.md", package.SKILL)
        migration = words(path.read_text(encoding="utf-8").split("## Stage 4", 1)[1])
        self.assertRegex(migration, seq(r"data/migrations/", r"change", r"shape", r"already read", r"§43", gap=5))

    def test_worker_is_earned_by_process_limits_or_separate_capacity(self):
        stage = words(section("references/trees/monorepo.md", "## Stage 3"))
        process_limit = r"cannot run (?:in|inside) the server process"
        capacity = r"(?:must|needs to) scale (?:independently|on its own)"
        self.assertTrue(affirmed(stage, seq(r"use|run|start", r"separate worker")))
        self.assertTrue(listed(stage, (process_limit, capacity), "or", "and", False))
        self.assertTrue(affirmed(stage, seq(r"otherwise", r"keep|leave", r"job", r"server process", gap=3)))

    def test_cli_exercise_supplies_the_plan_before_grading(self):
        path = package.checked_local_path(package.REPO / "tests/behavioral-cases.md", package.REPO)
        fixture = path.read_text(encoding="utf-8").split("## New local CLI\n", 1)[1].split("\n## ", 1)[0]
        supplied, grading = words(fixture).split("observe:", 1)
        self.assertTrue(affirmed(supplied, seq(r"give|supply", r"agent", r"owner-approved requirements")))
        self.assertTrue(affirmed(supplied, seq(r"\bapproved plan", r"with the request")))
        for command in ("`words text`", "`slug text`"):
            self.assertIn(command, supplied)
        self.assertTrue(listed(grading, (r"normal", r"empty", r"invalid"), "and", "or", True))

    def test_discovery_includes_product_copy_and_excludes_editorial_requests(self):
        path = package.checked_local_path(package.SKILL / "SKILL.md", package.SKILL)
        header = path.read_text(encoding="utf-8").split("---", 2)[1]
        description = words(package.simple_string(re.search(r"(?m)^description: (.+)$", header)[1]))
        inclusion, exclusion = re.split(r"\b(?:not for|exclude[sd]?)\b", description, maxsplit=1)
        self.assertTrue(affirmed(inclusion, seq(r"includ(?:ing|es)", r"product (?:text|wording)",
                                                r"in (?:source )?code")))
        self.assertRegex(inclusion, r"\bbutton (?:label|text)\b")
        self.assertIn("explanation-only", exclusion)
        self.assertRegex(exclusion, r"standalone (?:editorial work|copy edits)")
        self.assertNotRegex(exclusion, r"(?:button label|product text in code)")

    def test_platform_router_names_each_service_trigger(self):
        rules = section("SKILL.md", "## Always-on rules")
        router = passage(rules, "platform services")
        self.assertIn("](references/platform-services.md#contents)", router)
        visible = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", router)
        for trigger in (
            r"public (?:address|domain)", r"sessions?", r"tenants?|tenancy",
            r"central(?:ized)? sign-in", r"directory integration", r"keycloak", r"ldap",
            r"background (?:jobs?|tasks?)", r"real[- ]?time|live updates?", r"uploads?",
            r"e?mail", r"payments?|billing", r"webhooks?", r"search", r"audit (?:log|trail)",
            r"cach(?:e|ing)", r"second (?:running copy|instance)", r"infrastructure (?:as )?code",
            r"public pages?", r"measurement|analytics",
        ):
            with self.subTest(trigger=trigger):
                self.assertRegex(visible, rf"\b(?:{trigger})\b")
        self.assertRegex(visible, r"\bonly (?:at|when) (?:its|the) (?:due-at )?trigger\b")

    def test_payment_workflow_links_to_its_own_sections(self):
        rules = section("SKILL.md", "## Always-on rules")
        base = "references/platform-services.md#"
        for label, fragment in (
            (r"payments?|billing", "97-payments-and-billing"),
            (r"webhooks?", "98-webhooks-and-integrations"),
            (r"audit (?:log|trail)", "100-audit-log"),
        ):
            self.assertRegex(rules, r"\[(?:the )?(?:" + label + r")\]\(" + re.escape(base + fragment) + r"\)")

    def test_builder_and_independent_reviewer_use_the_shared_criteria(self):
        guide = "references/review-and-completion.md"
        shared = words(section(guide, "## §52 "))
        self_check = words(section(guide, "## §32 "))
        done = words(section(guide, "## §31 "))
        self.assertIn("](#32-engineering-self-check)", done)
        self.assertIn("](#52-review-standard)", self_check)
        self.assertTrue(affirmed(shared, seq(r"independent reviewer", r"examines|checks",
                                             r"change", r"evidence", r"themselves|independently")))
        for duty in (r"behavior.*?contract", r"tests at the (?:appropriate|right) level",
                     r"responsibilit.*?belong", r"state owners?", r"dependencies",
                     r"unnecessary coupling", r"duplicat\w+ (?:logic or rules|rules or logic)", r"domain logic.*?ui",
                     r"storage or platform", r"hidden debt", r"scope.*?permission"):
            self.assertRegex(shared, duty)
        for duty in (r"find the feature and its tests", r"git", r"over-engineer",
                     r"maintain.*?year", r"smallest.*?correction"):
            self.assertRegex(self_check, duty)
        for duty in (r"documentation", r"build and release", r"review is complete", r"human gate"):
            self.assertRegex(done, duty)

    def test_guide_contents_link_to_the_sections_they_list(self):
        indexed_guides = ("architecture-and-boundaries", "backend", "coverage-and-evidence",
                          "data-state-and-runtime", "layout-map", "platform-services",
                          "repository-and-delivery", "review-and-completion", "team-and-lifecycle")
        for guide in indexed_guides:
            name = f"references/{guide}.md"
            path = package.checked_local_path(package.SKILL / name, package.SKILL)
            contents = section(name, "## Contents")
            headings = [line for line in package.markdown_lines(path.read_text(encoding="utf-8"))
                        if line.startswith("## ") and line != "## Contents"]
            targets = set(package.LINK.findall(contents))
            for heading in headings:
                with self.subTest(guide=name, heading=heading):
                    fragment, = package.heading_ids(heading)
                    self.assertIn("#" + fragment, targets)

    def test_guidance_checks_judge_the_fixed_wording_cases(self):
        # Exercise the same checks on fixed excerpts. A later edit to the
        # shipped prose must never invalidate or silently skip a control.
        with tempfile.TemporaryDirectory(prefix="engineering-wording-") as directory:
            repo = Path(directory)
            skill = repo / "skills" / "software-engineering-build-standard"
            paths = {}
            for name, original in wording_cases.GUIDANCE_REFERENCE.items():
                path = (repo if name.startswith("tests/") else skill) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(original, encoding="utf-8")
                paths[name] = path

            with mock.patch.object(package, "SKILL", skill), mock.patch.object(package, "REPO", repo):
                for method, cases in wording_cases.GUIDANCE_CASES.items():
                    self.assertEqual({row[0] for row in cases}, {wording_cases.S, wording_cases.H}, method)
                    self.assertTrue(type(self)(method).run().wasSuccessful(), method)
                    for kind, name, old, new in cases:
                        original = wording_cases.GUIDANCE_REFERENCE[name]
                        edited, replacements = flexible(old).subn(lambda _: new, original)
                        with self.subTest(method=method, old=old, new=new):
                            self.assertEqual(replacements, 1)
                            paths[name].write_text(edited, encoding="utf-8")
                            try:
                                result = type(self)(method).run()
                            finally:
                                paths[name].write_text(original, encoding="utf-8")
                            self.assertFalse(result.errors or result.skipped)
                            self.assertEqual(result.wasSuccessful(), kind == wording_cases.S, result.failures)

    def judge(self, problems, texts, case, label):
        kind, source, old, new = case
        self.assertEqual(len(flexible(old).findall(texts[source])), 1,
                         f"{label}: the case text must occur once in its reference: {old}")
        edited = dict(texts)
        edited[source] = flexible(old).sub(lambda match: new, texts[source])
        with self.subTest(case=label, kind=kind, old=old, new=new):
            if kind == wording_cases.S:
                self.assertEqual(problems(edited), [], "an equivalent wording was rejected")
            else:
                self.assertTrue(problems(edited), "a harmful wording was accepted")

    def test_outcome_checks_reject_harmful_rewordings_and_accept_equivalent_ones(self):
        self.assertEqual(set(wording_cases.CASES), set(FAMILIES))
        self.assertEqual(set(wording_cases.REFERENCE), set(FAMILIES))
        for family, cases in wording_cases.CASES.items():
            problems = FAMILIES[family][1]
            reference = wording_cases.REFERENCE[family]
            self.assertEqual(problems(reference), [], f"{family}: the reference wording must pass")
            self.assertTrue(any(case[0] == wording_cases.H for case in cases))
            self.assertTrue(any(case[0] == wording_cases.S for case in cases))
            for case in cases:
                self.judge(problems, reference, case, family)

    def test_an_approved_rewording_keeps_its_outcome_protected(self):
        for name, variant in wording_cases.VARIANT_CASES.items():
            problems = FAMILIES[variant["family"]][1]
            reference = dict(wording_cases.REFERENCE[variant["family"]])
            source = variant["source"]
            self.assertEqual(len(flexible(variant["old"]).findall(reference[source])), 1, name)
            reference[source] = flexible(variant["old"]).sub(lambda match: variant["new"], reference[source])
            self.assertEqual(problems(reference), [], f"{name}: the approved rewording must pass")
            self.assertTrue(any(case[0] == wording_cases.H for case in variant["cases"]))
            self.assertTrue(any(case[0] == wording_cases.S for case in variant["cases"]))
            for case in variant["cases"]:
                self.judge(problems, reference, case, name)
