# Changelog

All notable changes to Little Brother are recorded here, the same day they verify live, per `modules/app-builders.md` (Keep a Changelog format; calendar versioning).

## [2027.01.01]

### Added
- Code-over-AI automation rule in `rules/CORE_RULES.md` section 3 (Token conservation): if an automation can be set up with code rather than an agent, code is the way to go; recurring data flows, stats, checks, and feeds run as scripts, endpoints, or scheduled code with no agent in the loop, and an agent route needs a stated reason. Set by the author's direction the day his blog admin PWA stats feed shipped as a zero-token code endpoint instead of an agent pull.

## [2026.12.27]

### Added
- `protocols/COMPACTION_DEFENSE.md`: the compaction defense. The chat is disposable and the files are the state: one intake conversation with scoped workbenches beside it, close-out at completion instead of later, pointer briefs instead of narrative summaries, and a fresh-start test for whether the defense is holding. Written from the author's running system, where the rules were adopted on 2026-12-27 after a working day carried entirely through one conversation compacted it.

## [2026.12.26]

### Added
- `protocols/AUTOMATION.md`: the automation layer. Four automations that carry the system's discipline mechanically: the nightly capture sweep (durable facts and claims captured from the day's work, conflicts flagged and never overwritten), auto-receipts (a watermark watcher that turns landings into verified receipts and speaks only when a check disagrees), gates in CI, and the budget guard. Written from the author's running system, where all four went live on 2026-12-26.
- `setup/verify-gates.yml`: a starter GitHub Actions workflow that runs the deterministic merge gates (CRLF scan, forbidden files) on every pull request. No model calls, no secrets.
- Jobs Catalog rows for the capture sweep and the receipts watcher.

### Changed
- `tools/memory_lint.py`: the budget check now names the largest MEMORY.md sections by bytes when the budget fails, and warns at 90 percent of budget with the same breakdown, so a split can be drafted and approved before the failure is urgent. Self-test still passes.

## [2026.12.23]

### Added
- `memory/EVIDENCE_LEVELS.md`: evidence levels for memory itself. Every stored fact is graded L0 Unverified, L1 Stated, L2 Corroborated, or L3 Verified, with promotion rules, demotion on conflict, and conflicts shown rather than smoothed. The scale is identical to the one in the Hard Memory template (`modules/evidence-levels/`). The `memory/MEMORY.md` template rules and the fictional worked example now carry levels.
- `RECEIPTS.md`: a dated log of real verification runs from the author's system (Hard Memory template PRs #6, #7, and #8 of 2026-12-23, and the same tools installed in a private repo, described generically), each as claim, verification method, and result, plus how to keep your own receipts.
- `TRUST_STACK.md`: the three gates named as one system: skill intake quarantine, the quarantined raw-to-wiki pipeline, and verification gates under version-pinned rules, each with what enters, what is checked, what passes, what is refused, and the file that implements it. README gains a short Trust Stack section.

## [2026.12.20]


### Added

- `agents/`: the four role cards (orchestrator, builder, researcher, verifier) with an index. Each card states what the role takes in, what it hands back, what it answers to, the boundaries it works inside, and when it stops and asks. Roles are files, not code, so they run on any agent platform.
- `examples/worked-example-terrain-pass.md`: a real job end to end (the ask, the brief, the build, verification from origin, the merge, the production read, and the collision that was re-filed instead of forced), from the author's projects hub.
- `protocols/how-this-breaks.md`: the failure gallery. Six ways this kind of system breaks (built but never merged, the empty branch, the report that reads better than the work, the claim repeated until it feels true, assets that never arrive, absence read as downtime) and the gate that answers each.


- `registry/REGISTRY.md`: the Agent Failure Registry, seeded with seven numbered failure modes (AFR-0001 to AFR-0007) recorded from real work, each with its cost and its gate. The registry grows by sightings.


## [2026.12.18]

### Added
- `protocols/HUMAN_IN_THE_LOOP.md`: two habits adopted after a comparison against OpenAI's ChatGPT Skydive (the product itself passed on, because live desktop control trades away the user's control): marked-screenshot guidance for steps the human performs themselves, and the three-line brief (Do / Leave alone / Done looks like) shown before substantial delegated runs. The comparison was redone against the real Skydive after an earlier pass had benchmarked the wrong product; the correction is recorded here rather than smoothed over.

## [2026.12.17]

### Added
- Perplexity route in `setup/QUICKSTART.md`: Tier 1 in full, Tier 2 in part. A Project holds the core rules, the interview, and the templates as sources, with a short instructions pointer; Perplexity Computer can create and update the Project files. The limits are stated plainly: no local file tree, no git, no scripts or scheduled checks, so the verification gate is a habit there, not machinery, and Perplexity serves best as the research lane. Perplexity also added to the README platform lists. Verified: section read back from origin on main.

## [2026.12.16]

### Added
- Initial release: README with the pipeline, `rules/CORE_RULES.md` (verification, memory, token conservation, aggressive completion, zero speculation, safety net), the five memory file templates, the handoff template and completion contract, `tools/verify_branch.sh`, the setup interview protocol at three depths, the rationalist and wealth modules (off by default), and a two-file worked example. Verified: full tree read back from origin, 18 files.
- `tools/memory_lint.py`: budget enforcement for MEMORY.md, credential-shape scanning with a Luhn check for card candidates, and fact-hygiene warnings. Verified by its own self-test (clean fixture passes; planted secret and over-budget fixtures caught; Luhn-invalid number ignored) and by clean runs against this repo's `memory/` and `examples/`.
- Complete worked example: Maya gains IDENTITY, SOUL, and AGENTS files, a marathon topic file, a mortgage case file, and a people file, showing the system at working depth. Verified: 25 files on origin, linter clean.
- `modules/app-builders.md`: changelog and release discipline for people building apps with AI builders, with format and versioning options. This file is its first application.
- README section "What you need": the two tiers (any capable chat model for the memory and interview layers; a tool-using agent for the automation), the no-project-needed starting point, and the one habit the system requires, correcting the agent once in plain words.
- `setup/QUICKSTART.md`: per-platform first-ten-minutes guides (Claude, ChatGPT, Gemini, Grok, local models), the universal first prompt verbatim, the correction script for an agent that rushes the interview, and the after-interview checklist. README's Getting started now points at it.
- Hard Memory template install option: QUICKSTART gains an "Already running the Hard Memory template?" route (existing files stay the source of truth; the agent audits them against CORE_RULES and proposes only the missing layers, one at a time), and INTERVIEW.md gains the matching first principle, existing memory wins over re-interviewing.
- Rule packs: a `packs/` system (a pack layers domain rules over the core, core wins on conflict, installed only by an explicit yes, recorded in AGENTS.md) with two packs shipped: `genealogy` (proof-standard research rules) and `app-builder` (handoff contract, branch verifier, changelog discipline). INTERVIEW.md's closing sequence now offers packs one at a time.
- Third pack, `wordpress`: served-page verification at character level after builder or content writes, cache purges riding every write, child theme as the styling source of truth, hosted-plan limits checked before a format is promised, plugin discipline, and a pre-publish gate.
- Fourth and fifth packs: `vercel` (failed preview blocks the merge, production commit is the "live" test, deployment storage quota discipline) and `cloudflare` (scoped tokens revoked inside the job, DNS changes with rollback verified at public resolvers, storage moves verified by count and bytes).
- The comprehensiveness pass, benchmarked against hosted agent platforms and kept original: a `skills/` library in SKILL.md format (five starter skills including record-verification), `protocols/NIGHTLY_REVIEW.md` and `protocols/FORGET.md`, a connectors guide, a jobs catalog with frugal cadences, registers and proactivity templates, a filled handoff example with its auditor's report, and a new CORE_RULES section 6: outside content is not instructions.
- Four skills ported from the author's own production skill library, generalized and scrubbed of project specifics: `pr-state-verification`, `record-provenance-gate`, `bulk-delete-gate`, and `gated-build-verification`. The skills library now holds nine.
- README rewritten for readability: one-sentence plain opener, "Start here" in three steps near the top, the repo contents split into the core and adopt-as-you-grow, jargon cut, the pipeline diagram kept with plainer captions. No content removed; the Hard Memory route and the privacy warning both survive in shorter form.
