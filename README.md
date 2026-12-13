# An engineering standard for AI agents

![build standard: software that works today and is easy to change next month. A project layout drawn like an engineering plan: README.md at the top, then docs/, src/ and tests/](media/build-standard-hero.jpg)

**AI agents can build software that works today and is painful to change next month. A better prompt doesn't fix that. A standard the agent follows from the first file does.**

This is that standard, packaged as an Agent Skill. It makes structure, clear ownership, tests, documentation and Git hygiene (saving focused changes and keeping private files out of project history) part of the build instead of a clean-up job for later — and it scales down, so a small project stays small.

It is tool-agnostic. Nothing here depends on a particular model, CLI (a tool you use by typing commands), or framework.

The skill is in this repo — [`skills/`](skills).

**New to building software?** Start with the [new developer guide](docs/new-developer-guide.md).

---

## In practice

![The whole map: one entrypoint that sizes the work, ten guides with their rule ranges and the moment each becomes due, ten example trees, and the three promises — Human Gate, teach while building, never over-engineer](media/the-whole-map.png)

*This map shows the guides and project types in version 1.5.0. See the [current whole-project workflow](#whole-project-workflow) for planning, building and checking a project.*

---

## What it asks of an agent

- **Size the work first.** Before calling a fix tiny, the agent searches across files for anything connected to it. Tiny means the fix stands alone and leaves saved data unchanged. A typo in a button label gets the smallest safe change. Proofreading a standalone document is outside the skill. A new project gets its requirements, a map of its parts, a data model and a test plan before the first feature.
- **Show what you read (§18, §87).** Before substantial or architectural work, the agent quotes a safe line from each source where it can, flags disagreements and asks about important decisions still open. Tiny fixes skip this step.
- **Check what the project needs (§87–§90).** Reuse the project documents you have already approved and their requirement labels, so checks point back to what you asked for. Show what was proved, what does not apply and why, and what is still unfinished. The project-docs skill plans what to build; this skill builds it and checks the work.
- **Give every job one home.** Keep unrelated jobs out of one giant file. A long file is an alarm, never a verdict. A tiny fix in a long file gets a focused check. When a change adds a responsibility, materially grows the file, or exposes coupling that affects the work, §7 starts a review at 400 to 500 lines and asks for a written reason to keep a file over 1,000 lines whole. A file that does one job is never cut to meet a number. Rules about how the product works stay separate from screens and the code that saves data.
- **Think of the cases nobody mentioned (§105).** Two people booking the same slot, a refund after a cancellation, an empty basket: the agent writes each product rule down, walks its edge cases, asks you about the ones that matter and tests them.
- **Stay standing when it gets busy (§106).** Set limits so the server can refuse an oversized upload or ask callers to try again when it is full. Test a non-production copy under a stated load. Record which limits it reached, what callers saw and whether the work it accepted was finished or safely kept.
- **Plan for the step that fails halfway (§13, §67, §98).** When calling an outside service that is down would hold up people or other work, or run up cost, the server stops calling it for a while and tells people plainly. When one action changes two places and a result on one side only would break a promise, such as a payment taken and stock not reserved, the agent agrees with you beforehand whether to finish it, undo it or hand it to a person, and makes sure the action can be found again after a crash. A message the product promised is not lost because the server stopped. When a list is kept as a separate copy, a person who has just bought something is told plainly what to expect and is never left thinking the order is missing. Each applies only when the product reaches it.
- **Build the tests and the docs with the code.** Check where unfamiliar test and build commands point before running them.
- **Build the server and screens carefully.** Rules for how programs talk to each other, keeping the server running, protecting secrets such as service keys and packaging it in containers each say when they are needed. Screens handle loading, empty results, errors, success, accessibility, security and languages when needed.
- **Build the services the product needs (§91–§104).** Secure web addresses, remembering signed-in users, separating customer accounts, shared sign-in and existing staff directories ([Keycloak and LDAP, when needed](skills/software-engineering-build-standard/references/platform-services.md#keycloak-and-ldap--when-each-fits)), work done in the background, live updates, uploads, email, payments, updates sent by other services, search, records of important actions, reusing results and handling more traffic, server setup kept as code, public pages, usage measurement and error tracking — each only when needed, using what the project's tools already provide before adding a new service.
- **Look after the project as it grows.** Review by teammates, automated checks before changes are accepted, recorded decisions, releases, privacy and maintenance each apply when needed; a tool built by one person stays small.
- **Teach while building (§84).** Explain important choices in plain words when the person is new or asks for explanations; keep tiny tasks free of lessons.
- **Don't over-engineer.** No layer, interface, framework or folder without a real problem it solves.
- **Leave the big calls to the owner.** Replacing the architecture, changing how data is stored, risking data loss, or starting a recurring charge waits for the owner.

---

## Use it

### Whole-project workflow

For a whole project, use `project-docs` to agree on requirements and a plan, build with this standard, then get a clean `checkflow` result before deployment or handover. Equivalent approved documents also satisfy the planning step. If planning is missing, ask the owner before building unless an explicit owner-approved exception already covers the work. An ordinary feature in an existing project uses its accepted plan without another planning round.

### Install the skill

With Node.js and npm installed, one line makes it available across your projects.

macOS or Linux:

```bash
npx skills add workspace-labs/software-engineering-build-standard -g
```

Windows PowerShell (use the `.cmd` launcher so PowerShell's script execution policy does
not block npm's `.ps1` wrapper):

```powershell
npx.cmd skills add workspace-labs/software-engineering-build-standard -g
```

Or clone it and copy the whole skill folder by hand:

```bash
git clone https://github.com/workspace-labs/software-engineering-build-standard.git
```

Choose the user skill location for your agent, following its current documentation. For
Codex, the documented user location is `~/.agents/skills/`; Claude uses `~/.claude/skills/`:

**macOS or Linux (Bash)**

```bash
skill_root="$HOME/.agents/skills"        # Codex
# skill_root="$HOME/.claude/skills"      # Claude: use this instead
```

Then copy into a new destination. This refuses an existing folder or symlink, so an update
cannot silently mix old and new reference files. Back up an existing installation before
replacing it through your normal update workflow.

```bash
skill_source="software-engineering-build-standard/skills/software-engineering-build-standard"
skill_target="$skill_root/software-engineering-build-standard"
if [ -e "$skill_target" ] || [ -L "$skill_target" ]; then
  printf '%s\n' "Already exists: $skill_target. Back it up before updating." >&2
  false
else
  mkdir -p "$skill_root" && cp -R "$skill_source" "$skill_target"
fi
```

**Windows (PowerShell)**

Run from the directory containing the clone. These commands also refuse an existing
destination, including a hidden folder or link, rather than merging installations:

```powershell
$skillRoot = Join-Path $env:USERPROFILE '.agents\skills'   # Codex
# $skillRoot = Join-Path $env:USERPROFILE '.claude\skills' # Claude: use this instead
$skillSource = Join-Path $PWD.Path 'software-engineering-build-standard\skills\software-engineering-build-standard'
$skillTarget = Join-Path $skillRoot 'software-engineering-build-standard'
if (Get-Item -LiteralPath $skillTarget -Force -ErrorAction SilentlyContinue) {
  throw "Already exists: $skillTarget. Back it up before updating."
}
New-Item -ItemType Directory -Path $skillRoot -Force -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath $skillSource -Destination $skillTarget -Recurse -ErrorAction Stop
```

The bundled `agents/openai.yaml` supplies optional interface metadata; it is not required
for skill discovery. See [the official Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)
for discovery locations and metadata.

Agents can choose it when they build, extend, restructure or review software, or you can
invoke it explicitly as `$software-engineering-build-standard`. The entry point is
[`SKILL.md`](skills/software-engineering-build-standard/SKILL.md), with supporting reference
guides and [staged examples for ten project types](skills/software-engineering-build-standard/references/trees/README.md).
The [layout map](skills/software-engineering-build-standard/references/layout-map.md) gives
each piece's *due at* trigger, so nothing is created before the product earns it. A project's
own rules, recorded decisions and the owner's instructions always come first.

## Versions

The standard uses semantic versioning: a patch fixes wording; a minor version adds rules or
guidance that stays compatible; a major version removes a rule or changes its meaning.
Rule IDs are never renumbered.

To pin a version, use the newest published tag listed on the repository's
[GitHub Releases page](https://github.com/workspace-labs/software-engineering-build-standard/releases).
Replace the example tag `v1.5.0` below with that tag (`vX.Y.Z`):

```bash
git clone --branch v1.5.0 https://github.com/workspace-labs/software-engineering-build-standard.git
```

## Test it

From the repository root, Python 3.9 or newer runs offline checks of the skill's metadata, links, structure and rule citations using only the standard library.

macOS or Linux:

```bash
python3 -B -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
py -3 -B -m unittest discover -s tests -v
```

See [verification details](docs/operations/verification.md) and [CI](.github/workflows/check-skill.yml).

---

## Working on this repository

See [AGENTS.md](AGENTS.md), [the package scope](docs/scope.md) and
[the architecture and source boundaries](docs/architecture/overview.md). The installable source
stays in the skill folder; no empty application src/ scaffold is required.
[Verification and publication](docs/operations/verification.md) describes offline and behavioral
checks. [CHANGELOG.md](CHANGELOG.md) records updates, while
[findings and limits](docs/risks-and-debt.md) keep audit closure separate from universal assurances.

## What it costs

- **Slower first steps.** A new project spends its opening on a map, a data model and a test plan instead of features.
- **More questions for the owner.** Big decisions wait for a person, and some of those waits will feel slow.
- **It can't rescue a bad idea.** A standard shapes how something is built, not whether it was worth building.

**Worth it when:** the software has to outlive the week, or more than one agent or person will change it.

**Not worth it when:** it's a throwaway prototype. The standard itself says to keep those minimal.

---

## The shortest version

> Never build first and organize later. Give every piece a home, a check and a note from the first file — and keep it no more complicated than the product needs.

---

<sub>by Workspace Labs · <a href="https://github.com/workspace-labs/agent-builder-handoff">A builder handoff for AI agents</a> · <a href="https://github.com/workspace-labs/agent-health-checks">Health checks for AI agents</a></sub>
