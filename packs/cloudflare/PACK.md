# Pack: Cloudflare

For DNS, edge, and storage work on Cloudflare with an AI agent holding the wrench. Cloudflare changes propagate fast and fail quietly; the discipline is scoping, sequencing, and revoking.

## Standards

- **Tokens are scoped to the job, then revoked.** An API token gets the narrowest permissions that complete the task, an expiry where the platform allows one, and a revocation step written into the job itself, not left as a follow-up intention. A leftover broad token is an open door with your name on it.
- **DNS changes are planned before they are made.** Record the current values first (the rollback), make one change at a time, and verify resolution from a public resolver, not just the dashboard's green check. A dashboard confirmation proves the record saved; it does not prove the internet sees it.
- **Storage moves are verified by count and bytes.** Bucket migrations (for example to R2) finish only when object count and total bytes match the source, spot-checked by downloading real objects, not by trusting the transfer log.
- **Cache is a layer you control on purpose.** Purge after origin changes that users must see, know what your page rules and cache settings actually cover, and never debug a "broken" page before ruling out a stale edge cache.
- **Dashboard-only steps are named as such.** Some settings (certain AI-crawling, security, and billing controls) exist only in the dashboard, not the API. When a task hits one, the agent says exactly which click is the owner's, instead of reporting the task done or impossible.
- **Free tier first.** Cloudflare's free tier covers most personal infrastructure. Paid features are proposed with their cost stated, never enabled silently.

## Setup questions (asked at install, one at a time)

1. Which domains and buckets are in play, and what runs on them?
2. Who holds DNS authority today, and what is the rollback if a change goes wrong?
3. Which credentials exist already (tokens, and where they are stored), and which should be rotated or revoked?

## What this pack does not do

It does not transfer domains, change registrars, or alter billing without the owner's explicit go-ahead on the exact change, and it never stores a token in the repo or in memory files.
