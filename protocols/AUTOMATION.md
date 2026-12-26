# Protocol: The Automation Layer

A memory system runs on discipline: facts get written down, claims get checked, receipts get kept, budgets get enforced. Discipline held by habit fails on the tired night, the busy week, the session that ended early. The automation layer is the part of Little Brother that carries the discipline mechanically, so the record does not depend on anyone remembering to keep it.

Four automations do the carrying. Each one follows the standing rules for scheduled work: the lowest cadence that still serves its purpose, silence when there is nothing to report, an owner, a stop condition, and a delivery destination written down when the job is created.

## 1. The capture sweep

Once a day, in a quiet window, a job reads the day's conversations and the day's landed work, and captures what the sessions themselves missed: durable facts, decisions, corrections, and verified outcomes that never made it into a file.

- Captures go to the daily memory file, not straight into MEMORY.md. The daily file is the capture layer; promotion into the standing files stays a deliberate act.
- A fact about a status, a date, a count, or an identity also goes into the claims ledger, graded on the evidence scale in `memory/EVIDENCE_LEVELS.md` (L1 stated, L2 corroborated, L3 verified against a primary source or a live check).
- A new fact that contradicts a standing claim is never written over it. The conflict is recorded as a conflict and surfaced. Two contradictory claims standing side by side are a finding, not a filing error.
- The sweep reports only what it captured, in one line, plus any conflict it found. A day with nothing new is silent.

The sweep is the scheduled form of the Nightly Review (`protocols/NIGHTLY_REVIEW.md`). The review reflects; the sweep captures. Run both and they share one pass.

## 2. Auto-receipts

A receipt written from memory is a claim. A receipt generated from the event is evidence. A lightweight watcher polls the places work lands (the job inbox, the pull request list, whatever the local equivalent is) and, for each landing, a worker verifies it at the source and appends the receipt to RECEIPTS.md in the dated claim, check, result format.

- The poll itself is a cheap script with a watermark: it remembers where it last looked and only wakes the worker when something new has landed. No landing, no agent run, no cost.
- The worker's check names what it actually read: the merge SHA, the check runs, the report path. CONFIRMED is written only when the check supports it.
- The user hears about a landing only when a check disagrees: a job rejected at intake, a merge whose checks were not green, a report claiming work the source does not show. Routine verified landings are receipts, not messages.

## 3. Gates in CI

Half of verification is deterministic: line endings, forbidden files (configs, database dumps, secret-bearing files), whether a branch exists where the report says it does. Deterministic checks belong in continuous integration, running on every pull request whether or not a human remembers to run them. A gate that runs itself cannot be skipped on a tired night.

`setup/verify-gates.yml` is a starter workflow: it scans the files a pull request changes for CRLF line endings and for forbidden file types, and fails the request when it finds either. It makes no model calls and needs no secrets. Extend it with whatever checks your own work keeps failing; the registry (`registry/REGISTRY.md`) is the list of candidates, because every recorded failure mode that can be checked mechanically should be.

## 4. The budget guard

MEMORY.md has a size budget, and hitting it forces a prune or a split, never a bigger file. The guard makes the split cheap to approve: `tools/memory_lint.py` now names the largest sections by bytes when the budget fails, and warns at 90 percent of budget with the same breakdown. The weekly lint report carries a drafted split with it: which section, what detail moves to which topic or case file, and the one-line pointer that stays. The user's part shrinks to one decision, made before the failure is urgent.

## What automation never does here

- It never sends a message on an empty result. A schedule is not a heartbeat.
- It never overwrites a conflict, promotes a capture on its own authority, or treats a job's existence as proof the job ran. Verify the run, not the timetable.
- It never widens its own scope. An automation that starts doing work it was not created for gets disabled and reported, the same as a job that errors twice.
- It never trades accuracy for savings. When a cheaper run would weaken verification, evidence handling, or completeness, the saving is not taken.
