# Pattern Review: `nateherkai/AIS-OS` vs. Little Brother

- **Repository reviewed:** `https://github.com/nateherkai/AIS-OS`
- **Commit SHA reviewed:** `ce9cb93a1145da5daba84ea37208ec35fd03606e` (committed `2026-09-06 20:16:39 -0500`)
- **Review date:** `2026-12-24`
- **License:** MIT License (`© 2026 Nate Herk`), with trademark reservations on *"The Three Ms of AI™"* and *"The Four Cs of an AI OS™"* (note: GitHub's license detector reports `NOASSERTION` because the trademark clause is appended inside `LICENSE`)
- **GitHub star count on review date:** `2,067` stars (`563` forks, read from the GitHub API on `2026-12-24`)

**Summary:** AIS-OS is a personal AI operating system starter kit built specifically for Claude Code and OpenAI Codex. It pairs two mirrored operating manuals (`CLAUDE.md` and `AGENTS.md`) and a single-table tool registry (`connections.md`) with six dual-installed slash-command skills (`/onboard`, `/grill-me`, `/audit`, `/link`, `/level-up`, and `/3d-brain`), an editable intake form (`aios-intake.md`), an append-only decision log (`decisions/log.md`), and two trademarked coaching/architecture frameworks (the Three Ms and the Four Cs). Compared with Little Brother's platform-neutral Markdown architecture, verification gates (`TRUST_STACK.md`, `RECEIPTS.md`, `handoff/COMPLETION_CONTRACT.md`), and evidence-graded memory (`memory/EVIDENCE_LEVELS.md`), AIS-OS is heavier on CLI skill scaffolding and business-operator coaching, yet contributes several sharp operational mechanics—most notably cross-run system readiness audits with stable finding IDs, per-answer interview disk checkpointing, a domain connector registry, and raw-paste voice calibration.

---

## Pattern-by-Pattern Summary

| # | Pattern | Verdict | Reason | Cost |
|---|---|---|---|---|
| 1 | Six skills as a named verb set (`/onboard`, `/grill-me`, `/audit`, `/link`, `/level-up`, `/3d-brain`) | **REJECT** | Couples core workflows to slash-command CLIs, duplicates `setup/` and `protocols/`, and conflicts with Little Brother's platform-neutral Tier 1/Tier 2 design (`setup/QUICKSTART.md`). | Runtime lock-in and overlapping entry points beside existing Little Brother protocols. |
| 2 | `/onboard` interview (7-Q cap, raw pasted voice samples, archive-backed refresh) | **ADOPT (pattern only)** | `setup/INTERVIEW.md` already covers the interview and approval gate, but lacks the strict rule refusing mid-chat voice prose in favor of unedited pasted writing samples. | Adding one hard rule and a backup-on-refresh note to `setup/INTERVIEW.md`; zero runtime overhead. |
| 3 | `/grill-me` one-question interviews with per-turn disk saves & context promotion | **ADOPT (pattern only)** | `setup/INTERVIEW.md` holds answers in conversation context until the sitting ends; per-answer disk checkpointing protects multi-sitting discovery and fits Trust Stack Gate 2. | One file append + read-back per interview turn in tool-enabled setups; a small staging capture folder. |
| 4 | `/audit` (evidence-capped scoring, retrieval probes, dated reports, cross-run finding ledger) | **ADOPT (pattern only)** | Little Brother lints memory (`tools/memory_lint.py`), branches (`tools/verify_branch.sh`), and individual claims (`RECEIPTS.md`), but lacks a periodic whole-system readiness check with live retrieval probes and carried finding IDs. | One new audit skill/rubric doc, an ignored local reports folder, and on-demand token spend when run. |
| 5 | `/link` (minimal routing edit into manual/index without duplicating facts) | **ALREADY HAVE** | Covered by `memory/MEMORY.md` (`## Detail files`), `memory/REGISTERS.md`, `rules/CORE_RULES.md` (§2–3), and Hard Memory's `knowledge/staging/INDEX.md` + `tools/check_links.py`. | Zero new cost; minor reminder to read back newly added pointers per `CORE_RULES.md` §1. |
| 6 | `/level-up` (weekly Friday interview, close one audit gap, ship one artifact) | **REJECT** | Mandatory weekly artifact creation and client-KPI prompts clash with `setup/JOBS_CATALOG.md` and `skills/weekly-sweep/` ("silent on a quiet week") and embed trademarked attribution headers. | Recurring weekly token/attention spend and skill proliferation bias. |
| 7 | `/3d-brain` (local interactive 3D knowledge globe app) | **REJECT** | Ships a 1.66 MB prebuilt WebGL JS bundle and Node 22+ scripts for visual presentation, adding dependency and maintenance weight with no retrieval or verification benefit over plain files and FTS5 search. | Node 22+ dependency, ~1.8 MB+ code/vendor surface (~32 MB with demo media), and visual QA burden. |
| 8 | Three Ms operator framework (Mindset / Method / Machine) | **REJECT** | Trademarked framing (*The Three Ms of AI™*) with mandatory attribution clauses; non-trademarked operational habits (least privilege, boring determinism, kill dead jobs) are already in `rules/CORE_RULES.md`, `connectors/README.md`, and `setup/JOBS_CATALOG.md`. | Trademark/attribution encumbrance and 13.3 KB of coaching prose duplicating existing rules. |
| 9 | Four Cs structure (Context / Connections / Capabilities / Cadence) | **REJECT** | Trademarked taxonomy (*The Four Cs of an AI OS™*); Little Brother already defines its own unencumbered four-layer model (Memory & Rules, Connectors, Skills & Gates, Scheduled Cadence). | Trademark encumbrance and unnecessary renaming of Little Brother's own structure. |
| 10 | `CLAUDE.md` and `AGENTS.md` kept byte-identical | **REJECT** | Duplicates `memory/AGENTS.md`, invites silent drift on every edit, and fails for Tier 1 web/chat users (`setup/QUICKSTART.md`). A thin pointer beats mirrored files. | Double maintenance on every rule change and guaranteed parity drift. |
| 11 | `.claude/skills` canonical with `.agents/skills` mirror synced by script | **REJECT** | Duplicates 40 skill files across two directories and requires a `perl`-rewriting bash script (`scripts/sync-codex-skills.sh`) plus manual orphan cleanup. Little Brother uses one tool-agnostic `skills/` tree. | 2x file footprint, sync-script maintenance, and stale-mirror defects. |
| 12 | `aios-intake.md` as single source of truth for personalization | **REJECT** | Creates a competing source of truth once users correct `USER.md`, `MEMORY.md`, or `AGENTS.md` directly, contradicting Little Brother's "existing memory wins" rule (`setup/INTERVIEW.md`). | Dual-source-of-truth drift and risk of overwriting post-setup corrections. |
| 13 | `connections.md` registry seeded during setup (+ per-tool API reference notes) | **ADOPT (pattern only)** | `connectors/README.md` states connector rules in prose, but Little Brother has no starter table inventorying connected vs. disconnected domains, mechanism, auth store pointer, scope, and last check date. | One ~25-line template (`connectors/REGISTRY.md`) and a one-line row update when wiring or checking a tool. |
| 14 | `decisions/log.md` (append-only decision & rationale record) | **ALREADY HAVE** | Covered across `memory/AGENTS.md` (dated lessons with cost and rule), `memory/REGISTERS.md` (subject decision registers), `RECEIPTS.md` (verification log), and `CHANGELOG.md` (release log). | Zero new cost; adding another log would fragment existing records. |

**Verdict totals (14 patterns evaluated):** `4 ADOPT (pattern only)` · `2 ALREADY HAVE` · `8 REJECT`.

---

## Detailed Verdicts

### `ADOPT (pattern only)`

#### 1. System Readiness Audit with retrieval probes, evidence-capped rubric, and carried finding ledger (from `/audit`)
- **What it is:** A read-only readiness audit combining five concrete retrieval probes along declared routes, source-authority and freshness checks, an evidence-anchored scoring rubric (`0/1/3/5` with hard caps preventing folder or skill counts from masking unverified connections or absent cadence), automatically saved dated reports, and a carried finding ledger using stable IDs (`New`, `Still open`, `Resolved`, `Reopened`, `Not rechecked`, `No longer applicable`) that separates true fixes from newly collected evidence.
- **Why it earns its place:** Little Brother already verifies individual commits (`tools/verify_branch.sh`), memory file hygiene (`tools/memory_lint.py`), and discrete claims (`RECEIPTS.md`), and Hard Memory already has link/search checks (`TRUST_STACK.md`, `RECEIPTS.md`). What neither repo has yet is a periodic whole-system check verifying that a fresh session can actually retrieve key user facts, active case state, and connector routes end-to-end—and tracking unresolved system gaps across audits without losing or quietly dropping them.
- **What it costs:** Authoring one skill/protocol + rubric file (~150–200 lines of Markdown), defining an ignored local `audits/` folder (or private-repo equivalent), and token spend when the user invokes an audit. Keeping it on-demand (not scheduled weekly by default) preserves `rules/CORE_RULES.md` §3 frugality.
- **Concrete form here:** Add `skills/system-audit/SKILL.md` (plus a compact rubric reference) organized around Little Brother's own four unencumbered pillars—**Memory & Routing**, **Connectors**, **Skills & Gates**, and **Scheduled Cadence** (never the trademarked "Four Cs"). Include 5 retrieval probes against `memory/MEMORY.md` and `memory/REGISTERS.md`, evidence caps (unverified or manual-only items cannot score full marks), and a dated Markdown report saved locally with a carried finding ledger compatible with `RECEIPTS.md` verification discipline.

#### 2. Per-answer disk checkpointing & staging-to-canonical promotion for interviews (from `/grill-me`)
- **What it is:** During an interactive interview or design discovery session, after *each* user answer—before posing the next question—the agent writes a structured Q&A entry to a dated capture file on disk, marks superseded answers with links when corrected, and reads back the write to confirm persistence. User-confirmed durable facts are promoted into canonical context pages with backlinks, while tentative ideas, assistant suggestions, and unresolved flags (with owners) remain separated in the raw capture.
- **Why it earns its place:** `setup/INTERVIEW.md` already runs one question at a time and notes that Depth 3 is best done in sittings, yet it holds answers in conversation context until drafting at the end. In long sessions or across pauses, context compaction drops nuance and verbatim phrasing. Per-answer checkpointing closes that durability gap and extends `TRUST_STACK.md` Gate 2 (quarantined raw-to-wiki promotion) from external documents to live human interviews.
- **What it costs:** One extra append + read-back per interview turn in Tier 2 tool-using setups (chat-only Tier 1 users keep the existing single-sitting flow), plus a gitignored staging capture path (e.g., `memory/staging/interviews/` or `staging/interviews/`).
- **Concrete form here:** Extend `setup/INTERVIEW.md` (and optionally a `skills/discovery-interview/SKILL.md`) with a **Checkpointed Capture** mode for multi-sitting or Deep interviews: initialize a dated staging file before Q1, append and read back after every answer, label `[confirmed]`, `[tentative]`, and `[open -> owner]`, and promote only `[confirmed]` items into `USER.md`, `SOUL.md`, `MEMORY.md`, or case files with dated source citations (`L1 Stated` per `memory/EVIDENCE_LEVELS.md`).

#### 3. Domain Connector Registry table seeded at setup (from `connections.md`)
- **What it is:** A concise single-table registry covering core personal/operational domains (financials, communications, calendar, tasks, documents/notes, code/hosting) that lists the tool, access mechanism (`mcp`, `script`, `export`, `not connected`), secure-store auth pointer (never credential values), allowed scope, and last verified date—complemented by one short per-tool reference note capturing endpoints and query patterns.
- **Why it earns its place:** `connectors/README.md` sets strong rules ("One service, one connector, documented", "least access", "check its status before relying on it") and `setup/INTERVIEW.md` Depth 2 asks about tools and accounts, but Little Brother has no concrete registry template tracking which domains are live versus unconfigured. Giving the agent one lookup table prevents guessing what data is reachable (`CORE_RULES.md` §5) and surfaces stale or disconnected domains immediately.
- **What it costs:** One ~25-line template file (`connectors/REGISTRY.md`) and updating one row whenever a connector is added or health-checked; `tools/memory_lint.py` already scans text files for accidental secret values.
- **Concrete form here:** Add `connectors/REGISTRY.md` (distinct from `registry/REGISTRY.md`, the Agent Failure Registry) with columns `Domain | Tool | Mechanism | Scope (RO/RW) | Auth reference | Last verified | Doc`, seeded as `not connected` during `setup/INTERVIEW.md` Depth 2 and paired with per-tool files under `connectors/<tool>.md` as already prescribed in `connectors/README.md`.

#### 4. Uncontaminated raw-paste voice samples & archive-before-refresh (from `/onboard`)
- **What it is:** A strict interview rule forbidding users from *describing* their voice or typing fresh prose mid-chat when calibrating writing style, requiring instead 1–2 unedited samples pasted from real prior messages/documents (because chat-composed prose picks up the assistant's rhythm), paired with archiving prior versions before an interview refresh updates existing files.
- **Why it earns its place:** `setup/INTERVIEW.md` Depth 3 asks the user to describe how they write ("your phrases, your banned words"), and `memory/USER.md` / `memory/SOUL.md` store voice rules, yet self-described voice rules routinely produce stiff, generic drafts compared with real pasted writing samples. Meanwhile, rejecting the rest of `/onboard` (the 7-question business-only cap and unapproved one-shot overwrite) keeps Little Brother's broader life-first, human-approved interview intact.
- **What it costs:** Three lines in `setup/INTERVIEW.md` and one prompt line in `memory/USER.md` (`Voice and writing rules`); zero runtime or token cost.
- **Concrete form here:** Update `setup/INTERVIEW.md` (Depth 3 voice prompt, and optionally an optional question in Depth 2) to require 1–2 verbatim pasted external writing samples and explicitly reject mid-chat composed samples, while keeping `setup/INTERVIEW.md`'s existing rule that drafted updates require user approval and never silently overwrite existing memory.

---

### `ALREADY HAVE`

#### 5. `/link` — Routing new material into the operating manual/index
- **Covered by:** `memory/MEMORY.md` (`## Detail files`: "Topic files, case files, and registers this file points to, with one line on when to open each"), `memory/REGISTERS.md` ("`MEMORY.md` carries one line and a pointer"), `rules/CORE_RULES.md` (§2 memory discipline and §3 "prefer registers and indexes over raw dumps"; §1 "saved file is confirmed by reopening it"), and in the Hard Memory workflow, `knowledge/staging/INDEX.md` + `tools/check_links.py` (documented in `TRUST_STACK.md` and `RECEIPTS.md`).
- **Why no adoption is needed:** Adding a separate `/link` skill would duplicate an indexing rule Little Brother already enforces structurally without needing a slash command. Any gap is minor enough to leave as a one-line verification habit (reopen the added pointer target to confirm it resolves).

#### 6. `decisions/log.md` — Append-only decision & rationale log
- **Covered by:** `memory/AGENTS.md` (`## Conventions` entries recording `(Topic, learned YYYY-MM-DD): what happened, what it cost, and the rule it produced`), `memory/REGISTERS.md` (explicitly cites "decisions on a project" as a register pattern, plus "open questions"), `examples/cases/mortgage-2027.md` (case state and rationale), `RECEIPTS.md` (dated verification claims/outcomes), and `CHANGELOG.md` (same-day release log).
- **Why no adoption is needed:** Introducing a parallel `decisions/log.md` would split where project conventions, case decisions, and verification receipts live, creating the exact multi-source ambiguity Little Brother avoids.

---

### `REJECT`

#### 7. Six skills as a named verb set
- **Reason:** Bundling onboarding, interviewing, auditing, routing, weekly coaching, and 3D visualization into six slash commands anchors the system to CLI tools (Claude Code / Codex) and duplicates Little Brother's cleaner separation of `setup/` (one-time/refresh), `protocols/` (standing loops like `NIGHTLY_REVIEW.md` and `FORGET.md`), `rules/CORE_RULES.md`, and `skills/` (9 task and verification workflows). Tier 1 chat users (`setup/QUICKSTART.md`) do not have slash commands at all.

#### 8. `/level-up` (weekly Friday interview, close one audit gap, ship one artifact)
- **Reason:** Conflicts with Little Brother's frugality and silence rules (`setup/JOBS_CATALOG.md`, `skills/weekly-sweep/SKILL.md`: silent when nothing needs the user), biases toward creating a new artifact every week (contrary to `skills/README.md`: write a new skill only when explaining the same procedure twice), embeds business-consultant KPI gates ("500 new clients", "three buckets"), and injects mandatory *"Three Ms of AI™"* attribution headers into generated files. Little Brother's `protocols/NIGHTLY_REVIEW.md` + `skills/weekly-sweep/SKILL.md` already handle continuous improvement without forced weekly builds.

#### 9. `/3d-brain` (local interactive 3D knowledge globe)
- **Reason:** Ships 24 files per skill copy (including a 1.66 MB prebuilt `dist/app.js` bundle, Three.js vendor notices, and Node scripts) plus ~32 MB of demo media in `docs/media/` to render a localhost WebGL visualization. It adds a Node 22+ runtime requirement and third-party JS supply-chain surface while contributing zero verification, provenance, or retrieval improvement over Markdown registers and Hard Memory's stdlib SQLite FTS5 search (`tools/search_memory.py` noted in `RECEIPTS.md`).

#### 10. The Three Ms operator framework (Mindset / Method / Machine)
- **Reason:** *"The Three Ms of AI™"* is an explicitly reserved trademark of Nate Herk (`LICENSE`, `README.md`, `references/3ms-framework.md`), carrying mandatory attribution clauses. Adopting trademark-encumbered framing creates licensing friction for a clean MIT template. Its substantive operational rules—read-only first, deterministic steps before AI, eliminate waste, kill failing jobs, never impersonate the user—are already codified without coaching jargon in `rules/CORE_RULES.md`, `connectors/README.md`, `memory/PROACTIVITY.md`, and `setup/JOBS_CATALOG.md`.

#### 11. The Four Cs structure (Context / Connections / Capabilities / Cadence)
- **Reason:** Also explicitly trademarked (*"The Four Cs of an AI OS™"*, `README.md`). Little Brother already organizes around its own unencumbered four-layer architecture (Memory & Rules, Connectors, Skills & Verification Gates, Scheduled Cadence). Adopting the audit pattern from `/audit` must use Little Brother's own layer names, never the trademarked Four Cs label.

#### 12. `CLAUDE.md` and `AGENTS.md` kept byte-identical
- **Reason:** Little Brother already maintains `memory/AGENTS.md` as its workspace operating manual and supports six platforms (`setup/QUICKSTART.md`). Keeping two root files byte-identical doubles every edit, guarantees parity drift whenever a runtime legitimately differs, and provides zero benefit outside a Claude Code + Codex dual-CLI setup (where a one-line pointer file is strictly safer).

#### 13. `.claude/skills` canonical with `.agents/skills` mirror synced by script
- **Reason:** Duplicating every skill folder (40 mirrored files in AIS-OS) and relying on a manual bash script (`scripts/sync-codex-skills.sh`) to rewrite Markdown paths and warn on retired orphans is unnecessary complexity and a classic drift source. Little Brother keeps a single canonical `skills/` directory of plain Markdown `SKILL.md` files.

#### 14. `aios-intake.md` as single source of truth for personalization
- **Reason:** Maintaining a static intake file as the canonical source of truth after Day 1 breaks the moment a user edits `USER.md`, `SOUL.md`, or `MEMORY.md` directly or records a correction via `protocols/NIGHTLY_REVIEW.md`. Re-running scaffolding from `aios-intake.md` either clobbers later corrections or forces manual reconciliation. Little Brother's standing rule—"existing memory wins" (`setup/INTERVIEW.md`)—keeps `memory/` itself as the single source of truth.

---

## Top 3 Highest-Value Adoptions (Ranked)

1. **System Readiness Audit (`skills/system-audit/` + carried finding ledger)** — Add a read-only readiness skill and rubric mapped to Little Brother's four layers (Memory & Routing, Connectors, Skills & Gates, Scheduled Cadence) with 5 live retrieval probes, evidence caps, and dated local reports carrying stable finding IDs across runs.
2. **Per-Answer Interview Checkpointing (`setup/INTERVIEW.md` + `TRUST_STACK.md` Gate 2 extension)** — Update `setup/INTERVIEW.md` so multi-sitting and Deep interviews append and read back each Q&A to a dated staging capture file immediately after each answer, promoting only user-confirmed facts with backlinks.
3. **Domain Connector Registry (`connectors/REGISTRY.md`)** — Add a single starter table under `connectors/` tracking each domain's tool, mechanism, read/write scope, secure-store auth pointer, last health check, and doc link, seeded as `not connected` during `setup/INTERVIEW.md` Depth 2.

*(Honorable mention, outside Top 3: add a 3-line rule in `setup/INTERVIEW.md` Depth 3 requiring 1–2 verbatim pasted writing samples instead of mid-chat voice descriptions.)*

---

## Appendix: Stage 0 Inventory of `nateherkai/AIS-OS`

- **Reviewed commit SHA:** `ce9cb93a1145da5daba84ea37208ec35fd03606e`
- **Total tracked files:** `96` (`40` under `.claude/skills/`, `40` mirrored under `.agents/skills/`, `16` root/docs/reference/script files)
- **Key structural files identified:**
  - **Six `SKILL.md` pairs (canonical + Codex mirror):** `.claude/skills/{onboard,grill-me,audit,link,level-up,3d-brain}/SKILL.md` and `.agents/skills/{onboard,grill-me,audit,link,level-up,3d-brain}/SKILL.md`
  - **Framework & rubric docs:** `references/3ms-framework.md` (byte-identical to `.claude/skills/level-up/references/3ms-framework.md`), `.claude/skills/audit/rubric.md` (Four Cs rubric v2), `.claude/skills/audit/history.md`, `.claude/skills/audit/compatibility.md`, `.claude/skills/audit/templates/report.md`, `EXPANSIONS.md`, `README.md`
  - **Operating manuals:** `CLAUDE.md` and `AGENTS.md` (verified byte-identical via SHA-256: `139087ea433cf7dff3998473d101e25aecd465a9e2a3399b398a1347fe1e218c`)
  - **Personalization & registries:** `aios-intake.md` (byte-identical to `.claude/skills/onboard/assets/aios-intake.md`), `connections.md`, `decisions/log.md`
  - **Scripts & executable templates (never executed during review):** `scripts/sync-codex-skills.sh`, plus Node `.mjs`/`.js` files under `.claude/skills/3d-brain/` (`scripts/discover.mjs`, `scripts/scaffold.mjs`, `scripts/test-package.mjs`, and `assets/template/{build.mjs,codex-memory.mjs,config.mjs,serve.mjs,dist/app.js,src/*.js}`) and their mirrors under `.agents/skills/3d-brain/`

### Complete File Inventory (96 files)

| Size (bytes) | Path |
|---:|---|
| 108 | `.gitignore` |
| 3280 | `AGENTS.md` |
| 3280 | `CLAUDE.md` |
| 4809 | `EXPANSIONS.md` |
| 1246 | `LICENSE` |
| 14070 | `README.md` |
| 2241 | `aios-intake.md` |
| 0 | `archives/.gitkeep` |
| 1221 | `connections.md` |
| 0 | `context/.gitkeep` |
| 2915 | `decisions/log.md` |
| 451 | `docs/media/README.md` |
| 27186949 | `docs/media/3d-brain-demo.mp4` |
| 4750173 | `docs/media/3d-brain-preview.gif` |
| 13307 | `references/3ms-framework.md` |
| 2094 | `scripts/sync-codex-skills.sh` |
| 1804 | `.claude/skills/3d-brain/README.md` |
| 8580 | `.claude/skills/3d-brain/SKILL.md` |
| 267 | `.claude/skills/3d-brain/agents/openai.yaml` |
| 2533 | `.claude/skills/3d-brain/assets/template/README.md` |
| 53157 | `.claude/skills/3d-brain/assets/template/THIRD-PARTY-NOTICES.txt` |
| 10253 | `.claude/skills/3d-brain/assets/template/build.mjs` |
| 1860 | `.claude/skills/3d-brain/assets/template/codex-memory.mjs` |
| 2576 | `.claude/skills/3d-brain/assets/template/config.mjs` |
| 1661570 | `.claude/skills/3d-brain/assets/template/dist/app.js` |
| 8120 | `.claude/skills/3d-brain/assets/template/index.html` |
| 29656 | `.claude/skills/3d-brain/assets/template/package-lock.json` |
| 549 | `.claude/skills/3d-brain/assets/template/package.json` |
| 3724 | `.claude/skills/3d-brain/assets/template/serve.mjs` |
| 49643 | `.claude/skills/3d-brain/assets/template/src/app.js` |
| 2980 | `.claude/skills/3d-brain/assets/template/src/constellation.js` |
| 2511 | `.claude/skills/3d-brain/assets/template/src/growth.js` |
| 25468 | `.claude/skills/3d-brain/assets/template/style.css` |
| 1707 | `.claude/skills/3d-brain/references/acceptance.md` |
| 3699 | `.claude/skills/3d-brain/references/config.md` |
| 2051 | `.claude/skills/3d-brain/references/package-verification.md` |
| 3581 | `.claude/skills/3d-brain/references/portable-spec.md` |
| 1304 | `.claude/skills/3d-brain/scripts/discover.mjs` |
| 1980 | `.claude/skills/3d-brain/scripts/scaffold.mjs` |
| 7475 | `.claude/skills/3d-brain/scripts/test-package.mjs` |
| 15803 | `.claude/skills/audit/SKILL.md` |
| 157 | `.claude/skills/audit/agents/openai.yaml` |
| 9648 | `.claude/skills/audit/compatibility.md` |
| 8566 | `.claude/skills/audit/history.md` |
| 12050 | `.claude/skills/audit/rubric.md` |
| 2511 | `.claude/skills/audit/templates/report.md` |
| 7228 | `.claude/skills/grill-me/SKILL.md` |
| 235 | `.claude/skills/grill-me/agents/openai.yaml` |
| 10720 | `.claude/skills/level-up/SKILL.md` |
| 193 | `.claude/skills/level-up/agents/openai.yaml` |
| 13307 | `.claude/skills/level-up/references/3ms-framework.md` |
| 2175 | `.claude/skills/link/SKILL.md` |
| 214 | `.claude/skills/link/agents/openai.yaml` |
| 7888 | `.claude/skills/onboard/SKILL.md` |
| 219 | `.claude/skills/onboard/agents/openai.yaml` |
| 2241 | `.claude/skills/onboard/assets/aios-intake.md` |
| 1804 | `.agents/skills/3d-brain/README.md` |
| 8580 | `.agents/skills/3d-brain/SKILL.md` |
| 267 | `.agents/skills/3d-brain/agents/openai.yaml` |
| 2533 | `.agents/skills/3d-brain/assets/template/README.md` |
| 53157 | `.agents/skills/3d-brain/assets/template/THIRD-PARTY-NOTICES.txt` |
| 10253 | `.agents/skills/3d-brain/assets/template/build.mjs` |
| 1860 | `.agents/skills/3d-brain/assets/template/codex-memory.mjs` |
| 2576 | `.agents/skills/3d-brain/assets/template/config.mjs` |
| 1661570 | `.agents/skills/3d-brain/assets/template/dist/app.js` |
| 8120 | `.agents/skills/3d-brain/assets/template/index.html` |
| 29656 | `.agents/skills/3d-brain/assets/template/package-lock.json` |
| 549 | `.agents/skills/3d-brain/assets/template/package.json` |
| 3724 | `.agents/skills/3d-brain/assets/template/serve.mjs` |
| 49643 | `.agents/skills/3d-brain/assets/template/src/app.js` |
| 2980 | `.agents/skills/3d-brain/assets/template/src/constellation.js` |
| 2511 | `.agents/skills/3d-brain/assets/template/src/growth.js` |
| 25468 | `.agents/skills/3d-brain/assets/template/style.css` |
| 1707 | `.agents/skills/3d-brain/references/acceptance.md` |
| 3699 | `.agents/skills/3d-brain/references/config.md` |
| 2051 | `.agents/skills/3d-brain/references/package-verification.md` |
| 3581 | `.agents/skills/3d-brain/references/portable-spec.md` |
| 1304 | `.agents/skills/3d-brain/scripts/discover.mjs` |
| 1980 | `.agents/skills/3d-brain/scripts/scaffold.mjs` |
| 7475 | `.agents/skills/3d-brain/scripts/test-package.mjs` |
| 15803 | `.agents/skills/audit/SKILL.md` |
| 157 | `.agents/skills/audit/agents/openai.yaml` |
| 9648 | `.agents/skills/audit/compatibility.md` |
| 8566 | `.agents/skills/audit/history.md` |
| 12050 | `.agents/skills/audit/rubric.md` |
| 2511 | `.agents/skills/audit/templates/report.md` |
| 7228 | `.agents/skills/grill-me/SKILL.md` |
| 235 | `.agents/skills/grill-me/agents/openai.yaml` |
| 10720 | `.agents/skills/level-up/SKILL.md` |
| 193 | `.agents/skills/level-up/agents/openai.yaml` |
| 13307 | `.agents/skills/level-up/references/3ms-framework.md` |
| 2175 | `.agents/skills/link/SKILL.md` |
| 214 | `.agents/skills/link/agents/openai.yaml` |
| 7888 | `.agents/skills/onboard/SKILL.md` |
| 219 | `.agents/skills/onboard/agents/openai.yaml` |
| 2241 | `.agents/skills/onboard/assets/aios-intake.md` |
