# Pack: Vercel

For shipping web apps on Vercel with an AI agent in the loop. The platform is generous and mostly honest, but its quotas and preview system punish anyone who merges on hope.

## Standards

- **A failed preview deployment blocks the merge.** Always, including trivial and dependency-only changes. A red preview is the platform telling you the merged result will not build; merging anyway converts a warning into a broken main.
- **Merged is not live.** A change is live when the production deployment shows the merge commit. Verify the production build's commit against the merge before reporting anything as shipped.
- **Watch the storage quota like a budget.** On the free tier, deployment storage is capped and old deployments, including pruned previews, can keep counting against it for days after deletion. Prune previews routinely, and treat a quota warning as a work item, not background noise: a full quota stops deploys.
- **Preview before production, every time.** Features verify on the preview URL (the real build, the real environment) before the merge, not after.
- **Environment variables are secrets.** They live in the platform's settings, never in the repo, never in chat. An agent that needs one asks for it to be set in the dashboard, and works around its absence until it is.
- **Know which account and team you are deploying to.** Personal and team scopes, plan limits, and billing all differ. Confirm the scope before a deploy, a domain change, or a storage cleanup, and record it in the project file.

## Setup questions (asked at install, one at a time)

1. Which projects deploy where, under which account or team, on what plan?
2. What is the merge gate for each project: which checks and which preview state must be green?
3. Where does production get verified: the URL and the signal (build commit, version string, served output) the auditor checks?

## What this pack does not do

It does not upgrade plans, buy domains, or change billing. Those are the owner's calls, made in the dashboard, on the owner's word.
