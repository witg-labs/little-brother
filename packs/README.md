# Rule packs

A pack is an optional bundle of domain rules that layers over the core system: a profession, a craft, a community's standards. The core rules always win on conflict. A pack never rewrites memory files the user already has; it adds rules, conventions, and setup questions for one domain.

## How packs install

At the end of the setup interview, the agent offers each available pack **one at a time**, by name and one-line description, and installs only the ones the user accepts. A pack can also be installed later, the same way: offer, describe, wait for the yes. Installing a pack means:

1. Its `PACK.md` is read into the agent's standing rules for that domain.
2. Any setup questions in the pack are asked then, one at a time, and the answers recorded in the user's files (a topic or case file, not the pack itself).
3. The installed packs are listed in the user's AGENTS.md, so any future agent can see what is active.

## How to write a pack

One folder, one `PACK.md`, no code required. A good pack states: who it is for, the standards it enforces (as rules, not essays), the questions it asks at install, and what it deliberately does not do. Keep it short enough to read at install time. Packs people publish for their own trades and communities are welcome; a pack is just a folder in a repo.

## Packs in this repo

| Pack | For | Enforces |
|---|---|---|
| `genealogy/` | Family history and archive research | Primary records over compiled trees, image over index, no merge without a documented record, living people protected, conflicts shown rather than smoothed |
| `app-builder/` | Building software with AI builders | The handoff contract and verification gate, the changelog standard, and the merge discipline from `modules/app-builders.md` |
| `wordpress/` | Running a WordPress site with agent edits | Verify the served page (character level for rich content), purge caches with every write, child theme as the styling source of truth, plan limits checked before formats are promised, a pre-publish gate |
| `vercel/` | Shipping web apps on Vercel | Failed preview blocks the merge, merged is not live until production shows the commit, deployment storage quota watched like a budget |
| `cloudflare/` | DNS, edge, and R2 storage on Cloudflare | Tokens scoped to the job and revoked in the job, DNS changes planned with rollback and verified at public resolvers, storage moves verified by count and bytes |
