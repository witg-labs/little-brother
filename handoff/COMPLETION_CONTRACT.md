# Completion Contract: append to every implementation prompt

Any agent you delegate building work to works under this contract. Attach it verbatim to every handoff prompt.

## Before you report complete

1. **Push to origin.** `git push origin <branch-name>`. Your work does not exist until it is on origin.
2. **Include the branch URL** in your completion report.
3. **No pushed branch = not complete.** A "done" report without a branch URL will be rejected and you will be asked to push.

## Your completion report must contain

- Branch URL (from step 2)
- Commit SHA(s), copied exactly from `git rev-parse HEAD` after pushing. The auditor reads the branch head from origin and compares your reported SHA against it character for character. Any mismatch fails verification on the spot, including a correct prefix with a wrong tail. A SHA typed from memory or reconstructed is a failed receipt: origin is the only source of truth, and your report is evidence to be checked, never the value that gets trusted.
- What you changed (files, not vibes)
- Test/validation results (exact commands run, exact output)
- Anything you did NOT do from the prompt, and why
- Stop-and-report items: anything the prompt did not cover that you encountered

## Evidence rule

- A success claim without its evidence attached is not a claim. Every "passed", "verified", "live", or "fixed" in your report must name the exact command or check that produced it and quote its output.
- A visual-verification claim about rendered content must be backed by measurements read from the served artifact itself, never by looking at a preview and judging it fine.
- The auditor treats any success claim with no evidence named as unverified and re-checks it from origin before anything proceeds.

## Destructive-command blocklist

These never run unless the brief itself names the command and authorizes it. If a run seems to need one, stop and report instead:

- `git reset --hard`, `git clean -fd`, `git checkout -- .` or `git restore .` (discards work)
- `git push --force` or `--force-with-lease` on any branch
- `rm -rf` on anything outside the repo working tree
- `DROP` or `TRUNCATE` on any database table, or any database write outside the task's own gated apply script

## Standing rules (every prompt)

- No merge, no PR, unless the brief says otherwise. The human merges after the auditor verifies the diff.
- No synthetic or placeholder data where real data is the deliverable: no invented identifiers, coordinates, values, or records. Test fixtures use real published examples.
- Stop-and-report on anything the prompt does not cover. Do not improvise scope.
