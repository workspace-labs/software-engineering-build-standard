"""Acceptance cases for the outcome checks on the 1.23.0 halfway-failure instructions.

REFERENCE holds the approved wording of each passage as it stood when these cases were
written. The cases are applied to that fixed text, never to the live instructions, so
every case stays active however the instructions are later reworded.

A "harmful" case removes, reverses, weakens or narrows a duty, so the checks must report
a problem. A "safe" case says the same thing in other words, so the checks must stay
silent. An empty replacement deletes the old text.

CASES: (kind, source, old text, new text), one change to the reference.
VARIANT_CASES: an approved rewording is applied to the reference first; its own cases
then keep the same outcome protected in the new wording.
"""

H, S = "harmful", "safe"

OUTAGE = [
    (H, "rule", 'After repeated failures, stop sending new calls to that service for a short time and give callers the agreed answer at once; "temporarily unavailable, try again later" can be the whole answer, and it never reports as done what the service has not confirmed (§42, §71).', ""),
    (H, "rule", ", and it never reports as done what the service has not confirmed", ""),
    (H, "rule", "No reply in time is a failure, and so is an error reply saying the service itself is unavailable or broken.", ""),
    (H, "rule", "A valid business refusal, such as a declined card, is an answer and never counts as the service being down.", ""),
    (H, "rule", "Then let one trial call through: success restores normal calls, and a failed trial starts another pause.", ""),
    (H, "rule", "The owner decides the answer when it changes money, access or data.", ""),
    (H, "rule", "An occasional call whose failure delays nobody, holds up no other work and multiplies no cost needs only the timeout and retry rule above.", ""),
    (H, "rule", "Test it with the service held down: new requests get the answer promptly, calls to it stop, and an unrelated healthy action still works.", ""),
    (H, "boundary", "A pause when it stays down is due only where §67 says an outage does harm.", ""),
    (H, "rule", "new requests get the answer promptly", "new requests wait"),
    (H, "rule", '"temporarily unavailable, try again later"', '"payment completed"'),
    (H, "rule", "and so is an error reply saying the service itself is unavailable or broken", "but an error reply saying the service itself is unavailable is ignored"),
    (H, "rule", "give callers the agreed answer at once", "let callers wait for the service"),
    (H, "rule", ", and it never reports as done what the service has not confirmed", ", and it may report the work as done"),
    (H, "rule", "No reply in time is a failure", "No reply in time is fine"),
    (H, "rule", "is an answer and never counts as the service being down", "counts as the service being down"),
    (H, "rule", "and a failed trial starts another pause", "and a failed trial is ignored"),
    (H, "rule", "success restores normal calls, and a failed trial starts another pause", "success starts another pause, and only a failed trial restores normal calls"),
    (H, "rule", "for a short time and give", "for good and give"),
    (H, "rule", "An occasional call whose failure delays nobody, holds up no other work and multiplies no cost needs only", "Every outside call needs more than"),
    (H, "rule", "nobody, holds up no other work and multiplies no cost needs only", "nobody and holds up no other work needs only"),
    (H, "rule", "where calling it through an outage can hold up other work, multiply cost or keep delaying a person's action", ""),
    (H, "rule", ", and an unrelated healthy action still works", ""),
    (H, "rule", "stop sending new calls to that service", "do not stop sending new calls to that service"),
    (H, "rule", "Then let one trial call through", "Then let no trial call through"),
    (H, "boundary", "is due only where §67 says an outage does harm", "is due for every outside system"),
    (S, "rule", "and a failed trial starts another pause", "and if the trial fails, pause calls again"),
    (S, "rule", "give callers the agreed answer at once", "return the agreed answer to callers immediately"),
    (S, "rule", "never counts as the service being down", "does not count as an outage"),
    (S, "rule", "new requests get the answer promptly", "new callers receive the answer without waiting"),
    (S, "rule", "holds up no other work and multiplies no cost", "blocks no other work and adds no cost"),
    (S, "rule", '"temporarily unavailable, try again later"', '"Payment status is unconfirmed. Please check again later."'),
    (S, "rule", "Test it with the service held down: new requests", "Test it with the service held down. New requests"),
    (H, "rule", "The owner decides the answer", "The builder decides the answer"),
    (H, "rule", "give callers the agreed answer at once", "give callers the agreed answer after the service recovers"),
    (S, "rule", "The owner decides the answer when it changes money, access or data.", "When the answer changes money, access or data, the owner decides it."),
    (H, "rule", "multiply cost or keep delaying", "multiply cost and keep delaying"),
    (H, "rule", "holds up no other work and multiplies no cost", "holds up no other work or multiplies no cost"),
    (H, "rule", "give callers the agreed answer at once", "give callers the agreed answer at once only when convenient"),
    (H, "rule", "The owner decides the answer", "The owner may decide the answer"),
    (H, "rule", "Then let one trial call through", "Then optionally let one trial call through"),
    (S, "rule", "delays nobody, holds up no other work and multiplies no cost", "multiplies no cost, holds up no other work and delays nobody"),
    (S, "rule", "can hold up other work, multiply cost or keep delaying a person's action", "can keep delaying a person's action, multiply cost or hold up other work"),
    (H, "rule", "for a short time", "for a long time"),
    (H, "rule", "let one trial call through", "let all calls through as a trial"),
    (H, "rule", "After repeated failures, stop sending", "After a single slow reply, never stop sending"),
    (H, "rule", "an unrelated healthy action still works", "an unrelated healthy action may break"),
    (S, "rule", "After repeated failures, stop sending new calls", "When it keeps failing, stop making new calls"),
    (S, "rule", "The owner decides the answer", "The owner chooses the answer"),
    (S, "rule", "calls to it stop", "no call reaches it"),
    (S, "rule", "Test it with the service held down", "Test it with the service kept down"),
    (H, "rule", "can hold up other work", "cannot hold up other work"),
    (S, "rule", "can hold up other work, multiply cost or keep delaying", "can hold up other work or multiply cost or keep delaying"),
    (S, "boundary", "is due only where §67 says an outage does harm", "is owed only when §67 says the outage causes harm"),
]

RECOVERY = [
    (H, "rule", "**when a result on one side only would break a promise.**", ""),
    (H, "rule", "Before the outside step starts, save that it is being attempted, with a reference that belongs to this one attempt and that the other side can be asked about later, such as the order number sent with a stock reservation; a reference that can be rebuilt from what is already saved serves too.", ""),
    (H, "rule", "The other side can succeed just before the app stops, so after a restart the app uses that reference to find out what happened; it never guesses, and never causes the effect a second time (§97 is the worked payment case).", ""),
    (H, "rule", "For each way it can stop halfway (§42, §105), decide with the owner whether to finish it later, undo the earlier step or hand it to a person.", ""),
    (H, "rule", "An undo such as a refund can fail too, so an unfinished case stays visible, has a named person or role who owns resolving it, and is never dropped silently.", ""),
    (H, "rule", "Writes that share one transaction need none of this.", ""),
    (H, "rule", "Test it: let the outside step succeed and lose its reply, stop and restart, then make a later step fail; show that the original action was found again, that there is one intended effect, and either the agreed outcome or a visible pending case with its owner.", ""),
    (H, "rule", "show that the original action was found again, that there is one intended effect, and either the agreed outcome or a visible pending case with its owner", "show that the service restarted"),
    (H, "rule", "such as the order number sent with a stock reservation", "such as the weekday, used for every reservation that day"),
    (H, "rule", "Before the outside step starts", "After the outside step finishes"),
    (H, "rule", "Before the outside step starts, save that it is being attempted", "Before the outside step starts, do not save that it is being attempted"),
    (H, "rule", "that belongs to this one attempt and ", ""),
    (H, "rule", "serves too", "is not enough"),
    (H, "rule", "it never guesses, and never causes the effect a second time", "it repeats the step"),
    (H, "rule", "has a named person or role who owns resolving it, ", ""),
    (H, "rule", "and is never dropped silently. Writes", "and may be dropped. Writes"),
    (H, "rule", "Writes that share one transaction need none of this.", "Writes that share one transaction need this too."),
    (H, "rule", "that there is one intended effect, ", ""),
    (H, "rule", "the original action was found again", "the original action was not found"),
    (H, "rule", "decide with the owner whether", "decide without the owner whether"),
    (H, "rule", "an unfinished case stays visible", "an unfinished case need not stay visible"),
    (S, "rule", "it never guesses, and never causes the effect a second time", "it does not guess, and the effect is never caused twice"),
    (S, "rule", "stays visible, has a named person or role who owns resolving it, and is never dropped silently", "stays visible to a named owner and is never silently dropped"),
    (S, "rule", "a reference that can be rebuilt from what is already saved serves too", "a reference reconstructed from what is already saved also works"),
    (S, "rule", "that belongs to this one attempt and that the other side can be asked about later", "that is unique to this attempt and that the other side can be queried about later"),
    (S, "rule", "show that the original action was found again", "show that the original attempt was identified"),
    (S, "rule", "Writes that share one transaction need none of this.", "These steps are unnecessary when the writes share one transaction."),
    (H, "rule", "the app uses that reference to find out what happened", "the app discards that reference"),
    (S, "rule", "Before the outside step starts, save that it is being attempted, with a reference", "Save that it is being attempted before the outside step starts, with a reference"),
    (H, "rule", "has a named person or role who owns resolving it", "may have a named person or role who owns resolving it"),
    (H, "rule", "save that it is being attempted, with a reference", "save that it is being attempted unless that is slow, with a reference"),
    (H, "rule", "decide with the owner whether", "optionally decide with the owner whether"),
    (H, "rule", "an unfinished case stays visible", "an unfinished case stays visible only until the next release"),
    (S, "rule", "has a named person or role who owns resolving it", "always has a named person or role who owns resolving it"),
    (H, "rule", "the app uses that reference to find out what happened", "the app uses that reference to guess what happened"),
    (H, "rule", "hand it to a person", "hand it to nobody"),
    (H, "rule", "Before the outside step starts, save", "Long after the outside step ends, save"),
    (H, "rule", "that there is one intended effect", "that there are two effects"),
    (S, "rule", "stays visible", "remains visible"),
    (S, "rule", "save that it is being attempted", "record that it is being attempted"),
    (S, "rule", "lose its reply", "have its reply lost"),
    (S, "rule", "decide with the owner whether to finish it later", "agree with the owner whether to finish it later"),
    (H, "rule", "has a named person or role who owns resolving it", "has a named person or role who receives updates about it"),
    (S, "rule", "An undo such as a refund can fail too", "An undo such as a refund may fail too"),
    (S, "rule", "then make a later step fail; show that", "then make a later step fail. Show that"),
]

OUTGOING = [
    (H, "rule", ": after a commit it can still be found following a stop, and after an abandoned change nothing is owed or sent", ""),
    (H, "rule", "Saving a row for what is owed in the same transaction as the change is the simple way, and the existing store can hold it with no queue service (§22).", ""),
    (H, "rule", "A product that already keeps a lasting list of its committed changes can deliver from that list and needs no second one.", ""),
    (H, "rule", "A job delivers afterwards and retries safely (§93).", ""),
    (H, "rule", "When several receivers are each owed the effect, account for each one separately: one receiver's success does not settle another's.", ""),
    (H, "rule", "A best-effort signal that nobody was promised, such as a usage count, needs none of this.", ""),
    (H, "rule", "account for each one separately: one receiver's success does not settle another's", "mark them all done after the first success"),
    (H, "rule", "it can still be found following a stop", "it cannot be found following a stop"),
    (H, "rule", "and after an abandoned change nothing is owed or sent", "and an abandoned change may still send"),
    (H, "rule", "with no queue service", "with a queue service"),
    (H, "rule", "and needs no second one", "and adds a second one"),
    (H, "rule", "such as a usage count, needs none of this", "such as a usage count, needs all of this"),
    (H, "rule", "in the same transaction as the change is the simple way", "in the same write as the change is required"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job delivers afterwards once and never retries"),
    (H, "rule", "A job delivers afterwards and retries safely", "No job delivers afterwards or retries safely"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job delivers afterwards and retries even when doing so is not safe"),
    (H, "rule", "one receiver's success does not settle another's", "one receiver's success settles the others"),
    (H, "rule", "what is owed must survive exactly when the change does", "what is owed need not survive when the change does"),
    (S, "rule", "account for each one separately: one receiver's success does not settle another's", "track each receiver independently: one receiver's success never settles another's"),
    (S, "rule", "one receiver's success does not settle another's", "delivery to one receiver leaves other receivers' deliveries outstanding"),
    (S, "rule", "When several receivers are each owed the effect, account for each one separately: one receiver's success does not settle another's.", "Delivery to one receiver leaves other receivers' deliveries outstanding."),
    (S, "rule", "and after an abandoned change nothing is owed or sent", "and an aborted change sends nothing"),
    (S, "rule", "with no queue service", "without a queue service"),
    (S, "rule", "is the simple way", "is the simplest way"),
    (S, "rule", "and needs no second one", "and does not add a second one"),
    (H, "rule", "it can still be found following a stop", "it can still be found only until a stop"),
    (S, "rule", "A job delivers afterwards and retries safely", "Afterwards a job delivers it, with safe retries"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job delivers beforehand and retries safely"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job delivers before commit and retries safely"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job delivers before the commit and retries safely"),
    (H, "rule", "A job delivers afterwards and retries safely", "A job may deliver afterwards and retry safely"),
    (H, "rule", "it can still be found following a stop", "it can still be found following a stop only if the server is idle"),
    (S, "rule", "A job delivers afterwards and retries safely", "A job then delivers and safely retries"),
    (S, "rule", "A job delivers afterwards and retries safely", "After the commit a job delivers it and retries safely"),
    (H, "rule", "exactly when the change does", "longer than the change does"),
    (H, "rule", "the existing store can hold it with no queue service", "a new queue service must hold it"),
    (H, "rule", "can deliver from that list", "must ignore that list"),
    (H, "rule", "A best-effort signal that nobody was promised", "A receipt that the customer was promised"),
    (S, "rule", "it can still be found following a stop", "it can be recovered after a crash"),
    (S, "rule", "Saving a row for what is owed in the same transaction as the change is the simple way", "The simple way is saving a row for what is owed in the same transaction as the change"),
    (S, "rule", "a lasting list of its committed changes", "a durable log of its committed changes"),
    (S, "rule", "what is owed must survive exactly when the change does", "what is owed survives whenever the change does"),
    (S, "rule", "A job delivers afterwards and retries safely", "A job delivers after commit and retries safely"),
    (S, "rule", "(§67): after a commit", "(§67). After a commit"),
]

READ_COPY = [
    (H, "rule", 'Name the record that holds the truth, how far the copy may lag, and what the person sees straight after a write, which always agrees with the record: their new order must not seem missing, and a plain "it will appear shortly" can be enough.', ""),
    (H, "rule", "Check a write that matters against the record, never against the copy.", ""),
    (H, "rule", "The copy can be rebuilt or caught up from the record, by a tested command or by a tested automatic catch-up where that is the supported way back.", ""),
    (H, "rule", "It obeys the same access rules as the record (§68), and repeating an update leaves no duplicate; §99 is the worked search case.", ""),
    (H, "rule", "A query that reads current records directly is not a copy and earns none of this.", ""),
    (H, "rule", "A copy kept for speed is earned by measurement first (§22, §45); a copy needed for another approved reason, such as a catalogue that works offline, needs no speed measurement.", ""),
    (H, "layout", "; a separately stored read copy also answers §13", ""),
    (H, "rule", ", and repeating an update leaves no duplicate", ""),
    (H, "rule", '"it will appear shortly"', '"your order was cancelled, please buy it again"'),
    (H, "rule", "never against the copy", "or against the copy"),
    (H, "rule", ", which always agrees with the record", ""),
    (H, "rule", "which always agrees with the record", "which sometimes disagrees with the record"),
    (H, "rule", "A copy kept for speed is earned by measurement first", "Every copy is earned by measurement first"),
    (H, "rule", "needs no speed measurement", "needs a speed measurement"),
    (H, "rule", "is not a copy and earns none of this", "is a copy and earns all of this"),
    (H, "rule", "when its delay or loss can change what a person sees or does", "always"),
    (H, "rule", "by a tested command or by a tested automatic catch-up where that is the supported way back", "by a tested command only"),
    (H, "rule", "by a tested command or by a tested automatic catch-up", "by an untested command or by an untested automatic catch-up"),
    (H, "rule", "It obeys the same access rules as the record (§68), and repeating", "Repeating"),
    (H, "rule", "It obeys the same access rules as the record", "It bypasses the same access rules as the record"),
    (H, "rule", "It obeys the same access rules as the record", "It does not obey the same access rules as the record"),
    (H, "rule", "their new order must not seem missing", "their new order may seem missing"),
    (H, "rule", "how far the copy may lag, ", ""),
    (H, "rule", "The copy can be rebuilt or caught up from the record", "The copy cannot be rebuilt or caught up from the record"),
    (S, "rule", "repeating an update leaves no duplicate", "applying the same update twice leaves just one copy"),
    (S, "rule", "never against the copy", "not against the copy"),
    (S, "rule", "Name the record that holds the truth", "Name the authoritative record"),
    (S, "rule", "needs no speed measurement", "needs no measurement"),
    (S, "rule", "which always agrees with the record", "which always matches the record"),
    (S, "rule", "The copy can be rebuilt or caught up from the record, by a tested command or by a tested automatic catch-up where that is the supported way back.", "The copy can be rebuilt or caught up from the record. Use a tested command or a tested automatic catch-up where that is the supported way back."),
    (H, "rule", "Check a write that matters against the record", "Skip checking a write that matters against the record"),
    (S, "rule", "It obeys the same access rules as the record", "The record's access rules apply to it as well"),
    (H, "rule", "It obeys the same access rules as the record", "It obeys the same access rules as the record only while online"),
    (H, "rule", "Check a write that matters against the record", "Check a write that matters against the record only when convenient"),
    (H, "rule", "Name the record that holds the truth", "You may name the record that holds the truth"),
    (H, "rule", "The copy can be rebuilt or caught up from the record", "The copy can sometimes be rebuilt or caught up from the record"),
    (S, "rule", "It obeys the same access rules as the record", "The copy and its record have the same access rules"),
    (H, "rule", "straight after a write", "a day after a write"),
    (H, "rule", "never against the copy", "and then against the copy"),
    (H, "rule", "how far the copy may lag", "how far the record may lag"),
    (H, "rule", "from the record, by a tested", "from a backup of the copy, by a tested"),
    (S, "rule", "A query that reads current records directly is not a copy", "Reading current records directly is not a copy"),
    (S, "rule", "Check a write that matters against the record", "Verify a write that matters against the record"),
    (S, "rule", "their new order must not seem missing", "their new order must never look missing"),
    (S, "rule", "A copy kept for speed is earned by measurement first", "A copy kept for performance needs a measurement first"),
    (H, "rule", "It obeys the same access rules as the record", "Only while online does it obey the same access rules as the record"),
    (H, "rule", "and what the person sees straight after a write", "but do not name what the person sees straight after a write"),
    (S, "rule", "and what the person sees straight after a write", "and also name what the person sees straight after a write"),
    (S, "rule", "(§22, §45); a copy needed", "(§22, §45). A copy needed"),
]

CASES = {"outage": OUTAGE, "recovery": RECOVERY, "outgoing": OUTGOING, "read copy": READ_COPY}

VARIANT_CASES = {
    "each receiver, reworded": {
        "family": "outgoing",
        "source": "rule",
        "old": "When several receivers are each owed the effect, account for each one separately: one receiver's success does not settle another's.",
        "new": "Delivery to one receiver leaves other receivers' deliveries outstanding.",
        "cases": [
            (H, "rule", "leaves other receivers' deliveries outstanding", "marks other receivers' deliveries done"),
            (H, "rule", "Delivery to one receiver leaves other receivers' deliveries outstanding.", "Delivery to one receiver settles every receiver."),
            (H, "rule", "Delivery to one receiver leaves other receivers' deliveries outstanding.", "Mark them all done after the first success."),
            (H, "rule", "Delivery to one receiver leaves other receivers' deliveries outstanding.", ""),
            (H, "rule", "leaves other receivers' deliveries outstanding", "does not leave other receivers' deliveries outstanding"),
            (S, "rule", "leaves other receivers' deliveries outstanding", "leaves the other receivers' deliveries pending"),
            (S, "rule", "Delivery to one receiver", "Success for one receiver"),
        ],
    },
}

REFERENCE = {
    "outage": {
        "rule": """\
- **A pause is due at the first outside service where calling it through an outage can
  hold up other work, multiply cost or keep delaying a person's action.** After repeated
  failures, stop sending new calls to that service for a short time and give callers the
  agreed answer at once; "temporarily unavailable, try again later" can be the whole
  answer, and it never reports as done what the service has not confirmed (§42, §71). No
  reply in time is a failure, and so is an error reply saying the service itself is
  unavailable or broken. A valid business refusal, such as a declined card, is an answer
  and never counts as the service being down. Then let one trial call through: success
  restores normal calls, and a failed trial starts another pause. The owner decides the
  answer when it changes money, access or data. An occasional call whose failure delays
  nobody, holds up no other work and multiplies no cost needs only the timeout and retry
  rule above. Test it with the service held down: new requests get the answer promptly,
  calls to it stop, and an unrelated healthy action still works.
""",
        "boundary": """\
- Each outside system sits behind one boundary (`infrastructure/external-services/`,
  §38) with a timeout (§67). A pause when it stays down is due only where §67 says an
  outage does harm. Its sandbox credentials are separate from live ones (§69).
  Never call a live third party from tests (§88).
""",
    },
    "recovery": {
        "rule": """\
- **A recovery path is due at the first business action that changes two places that
  save separately** (the product's own store and an outside system, or two stores),
  **when a result on one side only would break a promise.** Before the outside step
  starts, save that it is being attempted, with a reference that belongs to this one
  attempt and that the other side can be asked about later, such as the order number sent
  with a stock reservation; a reference that can be rebuilt from what is already saved
  serves too. The other side can succeed just before the app stops, so after a restart
  the app uses that reference to find out what happened; it never guesses, and never
  causes the effect a second time (§97 is the worked payment case). For each way it can
  stop halfway (§42, §105), decide with the owner whether to finish it later, undo the
  earlier step or hand it to a person. An undo such as a refund can fail too, so an
  unfinished case stays visible, has a named person or role who owns resolving it, and is
  never dropped silently. Writes that share one transaction need none of this. Test it:
  let the outside step succeed and lose its reply, stop and restart, then make a later
  step fail; show that the original action was found again, that there is one intended
  effect, and either the agreed outcome or a visible pending case with its owner.
""",
    },
    "outgoing": {
        "rule": """\
- When a saved change promises a later message or effect to another component, what is
  owed must survive exactly when the change does (§67): after a commit it can still be
  found following a stop, and after an abandoned change nothing is owed or sent. Saving a
  row for what is owed in the same transaction as the change is the simple way, and the
  existing store can hold it with no queue service (§22). A product that already keeps a
  lasting list of its committed changes can deliver from that list and needs no second
  one. A job delivers afterwards and retries safely (§93). When several receivers are
  each owed the effect, account for each one separately: one receiver's success does not
  settle another's. A best-effort signal that nobody was promised, such as a usage count,
  needs none of this.
""",
    },
    "read copy": {
        "rule": """\
**Further answers are due at the first copy of business data that is stored apart from
its record and updated after the write, when its delay or loss can change what a person
sees or does.** Name the record that holds the truth, how far the copy may lag, and what
the person sees straight after a write, which always agrees with the record: their new
order must not seem missing, and a plain "it will appear shortly" can be enough. Check a
write that matters against the record, never against the copy. The copy can be rebuilt
or caught up from the record, by a tested command or by a tested automatic catch-up
where that is the supported way back. It obeys the same access rules as the record
(§68), and repeating an update leaves no duplicate; §99 is the worked search case. A
query that reads current records directly is not a copy and earns none of this. A copy
kept for speed is earned by measurement first (§22, §45); a copy needed for another
approved reason, such as a catalogue that works offline, needs no speed measurement.
""",
        "layout": """\
| `application/commands/`, `application/queries/` | when reads and writes stop looking alike; a separately stored read copy also answers §13 |
| `application/services/` | the first job belonging to no single use case |
| `domain/entities/` | the first thing the product has rules about |
| `domain/rules/` | the first rule that must not live in a request handler |
| `domain/value-objects/` | the first value with its own validity (money, a coordinate, an identifier) |
| `domain/events/` | the first thing that happens because something else happened |
| `domain/interfaces/` | the first time the rules need the outside world — this is what keeps dependencies pointing inward (§9, §10) |
| `infrastructure/database/`, `repositories/` | the first stored row |
| `infrastructure/filesystem/`, `network/`, `external-services/` | the first file written, the first outside call |
| `infrastructure/messaging/` | the first queue or background job |
| `jobs/` | the first background or scheduled job — the job and its schedule are source (§93) |
| `realtime/` | the first screen that must change without a refresh, once polling is measured insufficient (§94) |
| `infrastructure/storage/` | the first uploaded or generated file the product keeps (§95) |
| `infrastructure/email/`, or `infrastructure/notifications/` when it also sends push or SMS | the first message the product sends to a person — one home, not both (§96) |
| `infrastructure/payments/` | the first money the product takes, or the first subscription it tracks (§97) |
| `api/webhooks/` | the first message another system sends to the product (§98) |
| `infrastructure/search/` | the first search the database's own features can no longer serve, by measurement (§99) |
| `audit/` | the first action someone will later ask "who did this?" about (§100) |
| `infrastructure/cache/` | the first thing measurably worth not computing twice — never earlier (§22) |
| `security/authentication/` | the first sign-in |
| `security/authorization/`, `permissions/` | the first thing one caller may do and another may not |
| `validation/` | the first check that lives outside a schema |
| configuration boundary such as `config/` | the first server setting — read configuration in one place, with `.env.example` at the app root when settings use environment variables (§49, §69) |
| `logging/` | the first error worth keeping, such as a save that could fail for a real user. When unsure, start the log. A missing log cannot be written afterwards. A one-file tool with no realistic failure needs no log. Never record a secret or personal data (§27). |
| `Dockerfile` at the app's build-context root | the chosen way to run or deliver the app uses a container image (§70) |
| `.dockerignore` beside the Dockerfile | the first Dockerfile, to keep excluded files out of its build context (§70) |
| `compose.yaml` at the local setup root | the first local multi-service setup, even when the app itself runs outside a container (§70) |
""",
    },
}
