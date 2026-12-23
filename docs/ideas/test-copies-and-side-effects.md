# Idea: a test copy must not cause real side effects

**Status: idea only, not decided.** Nothing in the skill has changed. Noted 2026-12-23.

## Source

[Database mirroring: how Stripe tests database changes with production traffic](https://stripe.dev/blog/database-mirroring-how-stripe-tests-database-changes-with-production-traffic)
(Stripe, 2026-12-15).

## What the article says

Stripe makes a copy of a live database and sends supported requests to both. The user only gets the
answer from the real one. Stripe then changes the copy, for example to a smaller server, and watches
what happens. Writes on the copy are tagged and filtered out, so other systems do not see the same
business event twice.

## What could be useful here

When a copy of a system is run for testing, its answers are thrown away but its side effects are not.
It could still send real emails, messages, payments or webhooks, or run scheduled jobs.

## What the skill already says

- Never call a live third party from tests:
  [platform services](../../skills/software-engineering-build-standard/references/platform-services.md), §98.
- Production data never goes to development or test environments; use synthetic data:
  [team and lifecycle](../../skills/software-engineering-build-standard/references/team-and-lifecycle.md), §79.
- Load-test a non-production copy with synthetic data:
  [backend](../../skills/software-engineering-build-standard/references/backend.md).

**The possible gap:** these cover tests and test data. No rule found so far says to turn off outgoing
effects when a whole copy of the system is running, such as a staging copy or a restored backup.

**The conflict:** Stripe's copy holds real data. That goes against the synthetic-data rule above, so
only the side-effects lesson fits, not copying live data.

## Possible wording

> Before starting a copy of a system, such as staging or a restored backup, turn off or redirect
> everything it can send out: email, messages, payments, webhooks and scheduled jobs. Check that
> nothing real can leave it.

## To decide

- [ ] Add the rule, or leave the skill as it is because the current rules are enough.
- [ ] If added: which section it belongs in, and when it is due.

Stripe's database proxy, cursor mapping and whole-shard copies are for its own scale and are not proposed.
