# Receipts

A receipt is a dated record of a claim and the check that backed it.
Not a testimonial, not a screenshot of a chat: what was claimed, how it
was verified, and what the check returned. This file is a working log
from the system Little Brother was taken from, kept in the open so the
verification habit can be inspected, not just described.

Entries use only public facts. Work on private repos is described
generically: the check happened and what it returned, never the
contents.

## How to read a receipt

Each entry has four parts:

- **Date:** when the check ran.
- **Claim:** what was said to be true.
- **Verified by:** the check itself. The strong forms are a read-back
  from the source of truth (the branch as it exists on the remote, the
  served page, the check runs on the pull request), not a builder's
  report about its own work.
- **Result:** what the check returned, including failures and fixes.
  A receipt that only records successes is a brochure.

## How to produce your own

1. Write the claim before you check it, in one sentence.
2. Check it at the source of truth, not at a copy: read the remote
   branch, the live page, or the record itself.
3. Record the result the same day, with the numbers the check
   returned. If it failed, record the failure and the fix as their
   own entry.
4. Keep receipts in a file like this one, in the repo they belong to.
   When someone asks how you know, the answer is a line in this file.

## The log

### 2026-12-23: Hard Memory template v1.1

- **Claim:** The quarantined wiki intake, FTS5 search, and link lint
  shipped in the Hard Memory template.
- **Verified by:** Pull request read back on the remote
  (witg-labs/hard-memory-template, PR #6), merge commit `432b0b7`,
  and a tree listing of origin main showing the new files present:
  `modules/wiki-intake/`, `tools/search_memory.py`,
  `tools/check_links.py`, `knowledge/raw/`, `knowledge/staging/`.
- **Result:** Merged. Both check runs green. The link lint ran on the
  shipped tree: 34 files, 0 broken links. The search index built over
  21 files and returned ranked hits.

### 2026-12-23: Template CI gates added through the web editor

- **Claim:** The two v1.1 gates (link lint, search smoke test) run in
  the template's CI, not just as a documented snippet.
- **Verified by:** Pull request #7 in witg-labs/hard-memory-template,
  made through the GitHub web editor because token pushes lacked the
  `workflow` scope. Merge commit `f59c889`. The workflow file was read
  back from origin main after the merge.
- **Result:** Merged. Both check runs passed, and the push run used
  the updated workflow, so the new steps ran and passed on the pull
  request that added them.

### 2026-12-23: Hard Memory template v1.2

- **Claim:** The intake bookkeeping shipped: compile-state register,
  staging master index, stale staging warning, richer staging
  frontmatter.
- **Verified by:** Pull request #8 in witg-labs/hard-memory-template,
  merge commit `83e8617`, tree listing of origin main showing
  `registers/ingest-register.csv` and `knowledge/staging/INDEX.md`,
  and the staging template read back with the new frontmatter fields.
- **Result:** Merged. Both check runs green. Link lint on the real
  tree: 35 files, 0 broken. A temporary fixture (a staging page 200
  days old, unverified, missing its source field) produced both new
  warnings and still exited 0, as designed; the fixture was deleted
  and never committed.

### 2026-12-23: The same two tools installed in a private repo

- **Claim:** The FTS5 search and link lint from the template work at
  the scale of a real, filled memory system, not just on a template.
- **Verified by:** A pull request in the author's private Hard Memory
  repo (PR #20 there), all 3 of its check runs passing, a tree
  listing of its main showing both scripts present, and a read-only
  index run against a scratch copy of the live local memory tree.
- **Result:** Merged. The read-only run indexed 334 files, including
  311 people pages, and returned ranked hits. No live memory files
  were modified. The run also found a real gap: the template checker
  did not URL-decode link targets, so a link to a filename with spaces
  read as broken. The fix went into the checker, not the content.

### 2026-12-23: Little Brother v2 (this release)

- **Claim:** Evidence levels for memory, this receipts log, and the
  Trust Stack write-up shipped in both public repos.
- **Verified by:** The pull requests for this release in
  witg-labs/little-brother and witg-labs/hard-memory-template, their
  check runs, and tree listings of both repos' main branches after
  merging.
- **Result:** Merged in both repos: hard-memory-template PR #9,
  merge commit `b012a09`; little-brother PR #1, merge commit
  `d214968`. Both repos carry a changelog entry for 2026-12-23.
