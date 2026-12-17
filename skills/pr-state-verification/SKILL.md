---
name: pr-state-verification
description: Check a pull request's live state (open, merged, checks, deploy) from the host itself before reporting or acting on it.
---

# PR State Verification

1. **Read live state before reporting it.** List open pull requests and read the specific PR's merge state and check status from the host before stating a count, a number, or who owns the next step. Memory, earlier conversation, and builder summaries are claims about the state, never the state itself.
2. **Check for duplicates before opening.** List open PRs on the branch or head ref first and reuse an existing one. Treat an aborted or uncertain PR attempt as possibly succeeded: check before retrying, or the retry becomes a duplicate.
3. **Read every check run, not the rollup.** A combined status can hide a failing suite behind a passing one. Require each named check run green, plus any preview deployment healthy, before calling a PR mergeable.
4. **Cite the receipt.** Report the merge SHA when you say a PR merged. Merged is not live: confirm the production deploy carries that SHA before calling the change shipped.
5. **Name the read.** Say what you checked and when, so a later session can tell a fresh read from a stale one.
