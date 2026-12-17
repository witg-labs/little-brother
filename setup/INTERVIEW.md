# Setup Interview Protocol

The system builds itself around the user through an interview, not through blank forms. The agent runs this protocol once at setup, then again in shorter form whenever the user's life changes shape.

## How the agent runs it

- **One open question at a time.** Never a list of questions in one message. Let the person answer fully before the next.
- **No leading questions.** Do not suggest the answer inside the question.
- **Record answers in the person's own words.** Do not summarize, reframe, or draft from them until the interview is complete and the person says to proceed.
- **Generate, then show.** After the interview, draft the memory files from the answers and show them to the person for approval before saving anything as standing fact.
- **Nothing activates without a yes.** Suggested scheduled jobs, watches, and automations are offered one by one at the end, each its own decision.
- **Corrections are permanent.** If the person corrects a fact at any point, record the correction exactly as worded and fix every file the old claim touched.
- **Existing memory wins.** The first question, before all others, is whether the person already has memory files (for example from the Hard Memory template). If they do, those files are the source of truth: do not re-interview what they already record. Audit them against `rules/CORE_RULES.md`, interview only the gaps, and propose any missing layers (contract, linter, modules) one at a time for a yes or no.

## Depth 1: Express (about 10 questions, running the same day)

1. What is your name, and what should I call you?
2. Where do you live, and what timezone are you in?
3. What do you do for work?
4. Who are the people closest to you?
5. What are the three things you are working on that matter most right now?
6. What do you wish you had help keeping track of?
7. How do you like to be talked to: short answers or full detail?
8. What should I never do without asking you first?
9. What is one thing you are tired of re-explaining to every new tool or person?
10. Is there anything you want me to leave alone entirely?

Produces: `USER.md`, a starter `MEMORY.md`, `IDENTITY.md` defaults, and the do-not-touch list.

## Depth 2: Standard (adds people, rules, and recurring work)

Everything in Express, plus:

- The important people, one at a time: who they are, how they relate to you, what is current with them.
- Your standing rules: how you name things, how you write, what quality standard your work is held to.
- Your tools and accounts: what you use, what connects to what, where your files live.
- Your recurring work: weekly, monthly, and seasonal obligations worth a scheduled check.
- Your verification needs: what kinds of claims should never be repeated to you without being checked first.
- Your money and admin surface, at whatever depth you are comfortable with: bills, renewals, deadlines.

Produces: `memory/people/` files, a full `AGENTS.md` conventions section, and a proposed list of scheduled jobs for approval.

## Depth 3: Deep (the full pass, best done in sittings)

Everything in Standard, plus:

- Your goals, with timeframes, and what progress actually looks like on each.
- Live cases and matters: anything with day-by-day position gets its own case file, with the current state and what is owed by whom.
- Your boundaries: topics that are parked, held, or closed, and how each should be handled if it resurfaces.
- Your voice: how you write to people you know versus strangers, your signature, your phrases, your banned words.
- Your history with the work: past failures of tools or assistants that shaped your rules, so the rules carry their reasons.

Produces: goal files, case files under `memory/cases/`, the boundaries list, and the voice section of `SOUL.md`.

## After any depth

The agent presents, in one sitting:

1. The drafted memory files, for approval or correction.
2. The suggested scheduled jobs, one tap each: accept, change, or decline.
3. The available rule packs from `packs/`, offered one at a time by name and one-line description: genealogy, app builder, wordpress, vercel, cloudflare, and any the person brings of their own (including an existing Hard Memory setup, whose files always stay the source of truth). Each accepted pack asks its own setup questions, then, and is recorded as installed in AGENTS.md.
4. A first-week checklist: the three highest-value things the system can take off the person's plate immediately.

Then the interview closes. The system runs on what was recorded, and the person never has to answer the same question twice.
