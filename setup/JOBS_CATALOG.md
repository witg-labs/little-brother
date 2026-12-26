# Jobs Catalog

Proven scheduled jobs, offered at setup and installable any time after. Every job here follows the frugality rule: the lowest cadence that still serves its purpose, and silence when there is nothing to report. A job that messages on empty results gets its cadence cut or gets deleted.

| Job | Cadence | Does | Reports |
|---|---|---|---|
| Morning brief | Weekdays, before the user's start time | Calendar, deadlines in the next 48 hours, anything that changed overnight | One short message; skips days with nothing on |
| Nightly review | Daily, quiet hours | The self-improvement pass in `protocols/NIGHTLY_REVIEW.md` | Nothing, unless a correction or an undelivered promise needs the morning |
| Capture sweep | Daily, quiet hours | The capture pass in `protocols/AUTOMATION.md`: durable facts, decisions, and outcomes from the day's work that never got filed, written to the daily memory file and the claims ledger | Only what it captured, in one line, and any conflict it found; silent on an empty day |
| Receipts watcher | Polls every 15 to 60 minutes | Watches the places work lands (job inbox, merged pull requests) and writes a verified receipt for each landing | Only when a check disagrees with the claim; routine landings are receipts, not messages |
| Weekly sweep | Weekly | The `weekly-sweep` skill over goals, cases, and deadlines | Only decisions needed and changes; silent on a quiet week |
| Price / availability watch | Daily at most, often weekly | Checks one named item or listing the user is waiting on | Only on a real change (price move, back in stock), never a heartbeat |
| Renewal radar | Monthly | Subscriptions, licenses, and memberships renewing in the next 45 days, with amounts | One list, once, in time to act |
| Free and discounted watch | Daily or weekly | Genuinely free offers in categories the user named | Report-only; claims happen only with the user's per-item approval |

Rules for every job: it has an owner (the user), a stop condition, and a delivery destination, all written into the job when it is created. A job the user deletes stays deleted. A job that errors twice gets fixed or disabled and reported, never left sending broken output.
