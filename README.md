# Little Brother: a personal AI operating system

Little Brother is a template for running your life and work with a persistent AI agent: one that remembers you, delegates work to other AI builders, verifies everything before calling it done, and improves its own rules as it goes. Not a watcher over you. A sibling beside you: it learns how you work, carries what you should not have to carry, and checks its own work before it brings it to you.

This is not a prompt. It is a working system, extracted from a live one that runs a software product, a research archive, a publication, and a household's paperwork for a one-person operation. The system ships with its discipline loaded and its owner's life at zero: the standards are at full strength, the personal content is yours to add.

## The pipeline

```
You (Director)
  Short directives. You set the standards. Final word on every call.
        |
The Agent (persistent, with memory)
  Holds your life and rules in files, so nothing gets re-explained.
  Plans the work, delegates it, tracks what is still open.
        |
Builders and tools (three lanes at once)
  AI coding builders - research models - browser and your accounts
        |
The Verification Gate
  Source checked before work is judged. Receipts read character for
  character. Every check green. Output verified at the destination.
  Nothing is "done" until it passes.
        |
Outputs
  Your products, your projects, your publications, your admin.
        |
Scheduled loop underneath
  Daily checks and watches, silent when there is nothing,
  feeding results back to the agent.
```

The gate is the part most setups skip, and it is the part that makes the rest trustworthy.

## What is in the repo

- `memory/` — the five standing files (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `MEMORY.md`) as templates with the rules for filling them.
- `rules/CORE_RULES.md` — the preloaded discipline: verification, memory, token conservation, aggressive completion, zero speculation, and the safety net.
- `modules/` — optional thinking frameworks that load only when their domain is in play (a rationalist decision lens, a wealth and execution lens). The load-on-demand pattern is itself the token rule, expressed as architecture.
- `handoff/` — the brief template and the completion contract every delegated job carries: push to origin, receipts checked, evidence or it did not happen.
- `tools/verify_branch.sh` — the auditor's script: origin check, full file list, line-ending scan, forbidden-pattern search, dependency detection.
- `tools/memory_lint.py` — the memory checker: enforces the MEMORY.md size budget, scans every text file for credential-shaped values (keys, tokens, private keys, card and ID numbers), and warns on actionable entries that carry no source or date. Run `python3 tools/memory_lint.py memory` before committing a filled memory, and `python3 tools/memory_lint.py --self-test` to prove the checker itself works: its fixtures include a planted secret and an over-budget file, both of which it must catch.
- `setup/INTERVIEW.md` — the setup protocol. Your agent interviews you (one open question at a time, three depths) and builds your files from your answers. You never face a blank form.
- `examples/` — a fictional person's filled files, so you can see the target depth before you start. Delete it when you begin.
- `skills/` — reusable workflows in SKILL.md format (inbox triage, meeting follow-up, scheduling, weekly sweep, record verification), scanned fresh whenever a task matches.
- `protocols/` — the nightly review (the self-improvement loop) and the forget protocol (complete removal on the user's order, verified by a re-search).
- `packs/` — optional domain rule packs installed by an explicit yes at setup: genealogy, app builder, wordpress, vercel, cloudflare.
- `connectors/` — how services get wired in: least access, credentials in the secure store only, a health check before any task depends on one.
- `setup/JOBS_CATALOG.md` — proven scheduled jobs with frugal cadences, and `memory/REGISTERS.md` and `memory/PROACTIVITY.md` for structured recall files and the user's proactivity settings.

## What you need

Little Brother is plain Markdown, so it is not locked to any AI service. What you get depends on which tier your setup reaches, and this page will not pretend otherwise:

- **Tier 1: any capable chat model** (Claude, ChatGPT, Gemini, Grok, and their peers). Attach or paste the files and the agent can run the setup interview, keep your memory files with you, and follow the rules inside a conversation. This tier alone delivers most of the value for most people: an agent that remembers you, stops asking the same questions, and works to your standards.
- **Tier 2: an agent with tools.** File access, a browser, the ability to run scripts, and scheduled jobs unlock the rest of the system: the memory linter actually runs, work gets delegated to builders and verified at the source, and watches fire while you are away. The rules travel to any platform; the automation depends on what your platform can do.

You do **not** need a project, a business, or an idea to start. The Express interview assumes nothing but a life: your work, your people, the things that matter right now, and what to leave alone. Projects and goals plug in at the Standard and Deep depths when they exist.

You do need one habit: correcting the agent when it gets something wrong, once, in plain words. The system's memory discipline turns a single correction into a permanent fix. Without that, no template can help you.

## Getting started

1. Clone this repo (or use it as a GitHub template) somewhere your agent can read and write.
2. Open `setup/QUICKSTART.md` and follow your platform's route: it has the exact first prompt to paste, which starts the setup interview in `setup/INTERVIEW.md` at Express depth.
3. Answer the questions. Approve the drafted files. Accept or decline the suggested scheduled jobs, one by one.
4. Work. The system keeps itself current as your life changes, under the rules in `rules/CORE_RULES.md`.

## What never goes in a repo like this

Your real memory files, once filled, are your life in text form. Keep the filled copy private. This template is the machine, emptied: publish the machine if you like, never the contents. No credentials, keys, account numbers, or private details of any person belong in any file here, filled or not. The secret scan in the core rules exists because this mistake is easy and permanent.

## License

MIT. Use it, adapt it, ship your own version. Credit appreciated, not required.

## Credit

Built and published by Written In The Genome, from a working system that runs daily. The method's companion piece, the memory layer on its own, lives in the WITG Hard Memory repo.
