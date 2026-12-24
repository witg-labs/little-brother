# The Trust Stack

Three gates that work as one system. Each one controls a different
way bad material enters a memory system: from outside, from the
agent's own compiling, and from work nobody checked. Most memory
setups have none of the three. Facts go in flat, at full weight, the
moment an agent writes them, and the file cannot tell a verified fact
from a plausible guess afterward.

The Trust Stack takes the other position: a fact, a skill, or a piece
of work starts with no trust and earns it by passing a gate. What each
gate checks, what may pass, and what is refused is written down below,
with the file that implements it.

## Gate 1: Skill intake quarantine

- **What enters:** Skills and workflows from outside the system:
  marketplaces, shared repos, anything written by someone else.
- **What the gate checks:** The package is read before it is run.
  Bundled scripts are scanned and read, never executed during review.
  A package that instructs an agent to run something on load is
  itself a finding.
- **What can pass:** A skill from a source the owner named, reviewed
  in quarantine, admitted with a checksum manifest so later tampering
  or silent edits are visible.
- **What is refused:** Anything installed straight from a marketplace
  listing or leaderboard, anything whose scanner badges are offered
  as the only evidence, anything whose scripts cannot be read first.
- **Implemented in:** The author's system as a quarantine skill and
  manifest process; the rule set travels with this repo's skills
  discipline (`skills/`, `rules/CORE_RULES.md`).

## Gate 2: Quarantined raw-to-wiki pipeline

- **What enters:** Raw sources: transcripts, articles, papers,
  records, anything an agent is asked to compile into knowledge.
- **What the gate checks:** Compilation happens in staging only.
  A human, or a named verification script plus a human, checks each
  claim against the raw source before it moves. The promoted fact
  carries its source, its date, and its evidence level (see
  `memory/EVIDENCE_LEVELS.md`): L1 at minimum, L3 only when the check
  ran against a primary source.
- **What can pass:** Verified, source-cited facts, promoted into the
  canonical files: memory, people pages, groups, registers. A
  compile-state register tracks every source, so recompiling is a
  provable no-op and nothing is processed twice.
- **What is refused:** Direct writes from compilation into canonical
  files. A staging page cited as the source for another promotion.
  A conflict smoothed over instead of recorded.
- **Implemented in:** The Hard Memory template, `modules/wiki-intake/`
  (protocol, staging and concept templates), with
  `registers/ingest-register.csv` and `knowledge/staging/INDEX.md` as
  its bookkeeping, and `tools/check_links.py` warning on stale or
  under-documented staging pages.
  https://github.com/witg-labs/hard-memory-template

## Gate 3: Verification gates under version-pinned rules

- **What enters:** Finished work: a builder's branch, a drafted file,
  a claim that something is done.
- **What the gate checks:** The work is read back from the source of
  truth and compared against the brief: the branch exists on the
  remote, a reported commit matches the remote head exactly, check
  runs are green (all of them, not a summary status), and the result
  is read where it will actually be used. Standing rules are pinned
  to a version, so the standard a job was checked against can be
  named afterward.
- **What can pass:** Work that survives the read-back. The receipts
  practice in `RECEIPTS.md` is this gate leaving a paper trail.
- **What is refused:** A builder's report accepted as its own proof.
  A merge on a failed preview or a red check run. A claim repeated
  from an earlier message instead of re-checked.
- **Implemented in:** This repo: `tools/verify_branch.sh`,
  `handoff/COMPLETION_CONTRACT.md`, `skills/pr-state-verification/`
  and the other verification skills, `registry/REGISTRY.md` (the
  failure modes each gate answers). In the Hard Memory template:
  `tools/` (facts freshness, forbidden patterns, link lint, search
  smoke test) running in CI under rules pinned in `rules/`.

## How the three gates work together

A skill arrives and sits in quarantine until it is read (Gate 1). A
source is compiled into staging and stays unverified until a human
gate promotes it, graded (Gate 2). The work that built both is itself
checked against the source of truth before it counts as done
(Gate 3). At every step the system can answer the same question: how
do you know, and where is that written down?
