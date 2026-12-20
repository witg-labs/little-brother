# Worked Example: The Terrain Pass

One real job, end to end: the ask, the brief, the build, the verification, the merge, and the complication. Names, numbers, and hashes are as they happened on 2026-12-19, in the projects hub repository (witg-labs/projects-), the playable town where each house opens one of the owner's apps.

## The ask

The owner had supplied a 32-tile terrain pack (16 water tiles, 16 ground tiles) and asked whether the town's ground and water had been rebuilt with them. It had not. The tiles were still sitting in a local folder. His direction: "Make sure it gets done asap."

That gap, between supplied and shipped, is the normal state of delegated work. The example exists to show the machinery that closes it.

## Step 0: Make the inputs reachable

A builder running in a container receives the brief and the repository, nothing else. Files on the owner's machine do not exist for it. So before any brief was written, the 32 tiles were staged into the repository itself, encoded, with a checksum manifest (SHA256SUMS-terrain.txt), and merged as PR #7. A job whose inputs are not in the repo is a job designed to stop at its own gate.

## The brief (condensed)

- Decode all 32 tiles to assets/game/tiles/ and verify every SHA-256 against the manifest before use. On any mismatch, stop and report; do not improvise a replacement.
- Rebuild the ground and water: curved pond shoreline with a deep center and an island, a walkable dock whose end tile casts at the far profile, a connected path network with a center crossroads, a cobble plaza, varied grass, a stone circle landmark.
- Frozen: building positions and door tiles, the building-to-link mapping, dialogs, fishing, movement, controls, and the analytics snippet (exactly one in the built page).
- Acceptance criteria written as checks a verifier can run, not impressions: checksum count, dock casting mechanism stated, door and mapping integrity, no horizontal overflow at 360px, snippet count.

## The build

The builder worked on branch bridge/terrain-pass and filed a report in the bridge repository: branch head 0d9af299c450760d0d9a079e2e4377e78f64b3c4, files changed, criteria addressed one by one. A report is a claim. Nothing in this system treats it as evidence.

## The verification

The orchestrator checked the branch from origin, not from the report:

- Branch head read from origin matched the report SHA character for character.
- 32 of 32 tile checksums verified against the manifest.
- Door positions unchanged (6 doors, same coordinates). Building-to-link URLs identical to main.
- Existing features intact in the served code: the full fishing table, the journal key.
- Diff in scope: ground, water, and the tile asset list; no frozen system touched.
- Zero em dashes and no line-ending flips in changed text. Checks 2 of 2 green, preview healthy, no merge conflicts.

Only then: merge. PR #8, merge commit 2bedb303e10f1236db623b7af0159f3a65b9a44d.

## Production, or it did not happen

A merge is not a delivery. The live site was read after the merge: the served script carries the new tile pack and the dock logic, and the tile files answer 200. That read is what makes the sentence "the terrain pass is live" a fact instead of a summary of one.

## The complication, kept visible

A second job (a larger joystick, with door-precision rules) had been built from an older main and collided with the terrain changes. It was not forced. Its changes were verified as correct, its branch was left alone, and the job was re-filed on top of the new main with the collision named in the brief. Sequencing problems are normal in parallel work; the discipline is that they surface as re-files, never as quiet force-merges or silent drops.

## What to copy

1. Inputs live in the repo, with checksums, before the brief is written.
2. Briefs name what is frozen as precisely as what is wanted.
3. Acceptance criteria are checks, not vibes.
4. Reports are claims. Verification reads the source.
5. Merged is a step. Live is the finish line, and only a read of the live thing proves it.
