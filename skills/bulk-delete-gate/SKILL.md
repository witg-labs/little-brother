---
name: bulk-delete-gate
description: Gate for any bulk deletion or duplicate cleanup: classify copies by folder context, build a manifest, and verify from a fresh listing before the batch runs.
---

# Bulk Delete Gate

## Classify every copy by its folder's role

- An exact content match proves the bytes match and nothing more. It does not prove a copy is waste.
- Copies inside assembled packets, submission folders, project bundles, and working folders are context for whoever opens that folder. Preserve them, or ask the user about those copies by name before trashing any.
- Backup trees, device backups, photo libraries, and frozen snapshots stay out of file-level deduplication entirely. Raise them as folder-level decisions for the user.
- Check ownership and sharing before planning: a copy in someone else's folder may refuse deletion, and the surviving count then differs from the plan.
- Choose the keeper in the canonical folder for that kind of document, and record why. Never let scan order pick the keeper.

## Build the manifest before anything is deleted

- Match duplicates by content fingerprint where the service provides one. Name and size alone do not establish that two files are the same document.
- The manifest lists each file, its full path, the keeper it duplicates, and the reason it is safe to remove. Split it into plainly redundant copies and copies whose folder role needs the user's call, and show the second group before acting.
- Confirm the trash or restore window the service actually offers and state it in the plan, so recovery is a known path, not a hope.

## Execute in batches and verify fresh

- Delete one small batch first and verify it from a fresh listing of the affected folders before running the rest. The cleanup tool's own log is a claim; the fresh listing is the evidence.
