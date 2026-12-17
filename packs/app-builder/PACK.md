# Pack: App Builder

For building software with AI builders under a verification gate. It bundles the repo's builder machinery into one install: the handoff contract, the branch verifier, and the changelog discipline.

## What installs

- `handoff/HANDOFF_TEMPLATE.md` and `handoff/COMPLETION_CONTRACT.md` become the required shape for every delegated build: staged execution, acceptance criteria, push-to-origin as a hard gate, and the report format.
- `tools/verify_branch.sh` becomes the auditor's first pass on every builder branch: origin check, full file list, line-ending scan, forbidden-pattern search.
- `modules/app-builders.md` is enabled: every app keeps a CHANGELOG and README to one standard, entries written the day a change verifies live, with the format and versioning options recorded per project.

## Standards

- **Builders build; the auditor verifies.** No builder's report is accepted at face value. Diff against the brief, receipts read from the source, checks green, and "live" only when the destination shows the change.
- **Branches only.** Builders push branches, never merge. Merging is a separate, verified step.
- **Fixup cap.** Two fixup rounds per branch; a third escalates the approach instead of repeating the attempt.
- **Complete code or surgical diffs.** No placeholders, no truncated blocks, no speculative APIs: verify against the project's actual dependencies first.

## Setup questions (asked at install, one at a time)

1. What are you building, and where does it live (repo, platform, deploy target)?
2. Who builds: which AI builder or tool, and what is it never allowed to do (merge, publish, spend)?
3. What does "verified live" mean for this project, concretely: the URL, build, or output the auditor checks?

## What this pack does not do

It does not pick your stack, host your code, or replace tests. It governs how delegated work is specified, checked, and recorded.
