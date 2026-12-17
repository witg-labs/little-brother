# Module: App Builders (changelog and release discipline)

For anyone building software with AI builders, which is where delegated work moves fastest and undocumented change hurts most. Off by default; enable it for any project with code and releases.

## The standard

- **Every app keeps a `CHANGELOG.md` and a `README.md`, to the same standard, in the repo root.** A project without both is unfinished, however good the code is.
- **The changelog entry is written the same day a change verifies live.** Not when it is coded, not when it is merged: when it is verified at the destination (production build confirmed, served output checked). An entry written earlier describes an intention, not a fact.
- **Entries record the receipt.** Each entry names what changed, why, and how it was verified (merge SHA, production build, check counts). A reader should be able to re-verify any entry from the entry alone.
- **The README is kept current in the same pass.** A change that alters setup, usage, or behavior updates the README in the same commit series as the changelog entry. Stale READMEs are bugs.

## Changelog format options (pick one per project, record the pick in the project's AGENTS.md)

1. **Keep a Changelog (default).** Versions as headings, changes grouped under Added / Changed / Fixed / Removed, newest on top, an `Unreleased` section at the top for work in flight. Best when humans read the file, which is most of the time.
2. **Release-notes style.** One narrative entry per version, written for users rather than builders. Best for shipped products with non-technical audiences. Costs more writing per release; pair it with option 1 or 3 underneath if builders also need the technical record.
3. **Generated from Conventional Commits.** The changelog is built from commit messages (`feat:`, `fix:`, `refactor:`) by a tool at release time. Cheapest to maintain, entirely dependent on commit discipline: a sloppy commit message becomes a sloppy changelog. Works only if the completion contract's commit rules are actually enforced.

## Versioning options

- **Semantic Versioning (default):** MAJOR.MINOR.PATCH. Breaking, feature, fix. The right choice for libraries and anything others depend on.
- **Calendar Versioning:** YYYY.MM or YYYY.MM.DD. The right choice for apps and templates whose story is "current as of," not compatibility. (Little Brother itself uses this module with Keep a Changelog format; its own versioning is recorded in its CHANGELOG.)
- **No public version, dated entries only:** acceptable for internal tools nobody installs. The dates and receipts still apply.

## Builder rules that ride along

- A delegated builder never writes the changelog entry for its own work before verification. The auditor writes it, or the builder writes it after the auditor confirms the change is live. Self-reported changelogs are how fictional features ship.
- A release is not announced until the changelog entry exists. If it is not in the changelog, it did not happen.
