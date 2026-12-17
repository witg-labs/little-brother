# Worked Example: A Filled Handoff and Its Verification

_Fictional. Maya's agent (Beacon) delegates a small build to a builder agent. This is what the handoff contract looks like filled in, and what the auditor's report looks like afterward. Names, project, and hashes are invented._

## The handoff

**Given:** Maya's audio-repair price list lives in a spreadsheet. Customers keep asking for it by email, one at a time.
**Task:** Build a single static web page from the spreadsheet export `prices.csv` (attached): one table, services and prices, her existing colors, no JavaScript frameworks, no tracking.
**Acceptance criteria:**
- Every row of the CSV appears exactly once, prices character-identical.
- The page renders correctly at phone width.
- Nothing else in the repo changes.
**Boundaries:** Branch only, named `builder/price-page`. No merge, no deploy, no new dependencies.
**Report back:** branch name, commit hash read from the remote, file list, and how each criterion was checked.

## The builder's report

> Branch `builder/price-page` pushed. Commit a1b2c3d4 (read from remote). Files: `index.html`, `style.css` added; nothing else touched. All 23 CSV rows present; prices spot-checked. Renders at phone width in the builder's preview.

## The auditor's verification (Beacon, before reporting to Maya)

- Branch exists on the remote: yes. Commit hash matches the report character for character: yes.
- File list from the remote: exactly the two files claimed: yes.
- Row count in the built page vs the CSV: 23 and 23. Prices compared programmatically, all identical: yes.
- Phone-width render checked from the served preview, not the builder's screenshot: yes.
- **Verdict: verified.** Merged on Maya's approval, changelog entry written the same day, per the app-builder pack.

_Note what the auditor did not do: it did not trust the spot-check claim, the preview screenshot, or the hash until each was read from the source. That is the whole job._
