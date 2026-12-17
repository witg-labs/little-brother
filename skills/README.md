# Skills

A skill is a reusable workflow: one folder, one `SKILL.md`, YAML frontmatter (`name`, `description`) over plain instructions. The agent scans this folder and loads a skill when a task matches its description. Editing a skill takes effect the next time it is used; there is no install step and no code required, though a skill may point at scripts in `tools/`.

Skills differ from packs and modules: a pack sets standing rules for a domain, a module tunes the agent's thinking for a class of problem, and a skill is a procedure the agent performs. Write a new skill whenever you catch yourself explaining the same procedure twice. Keep each one short enough to read in one sitting, and state its stop conditions: what it never does without asking.

| Skill | Does |
|---|---|
| `inbox-triage/` | Sorts an inbox into act / file / ignore with reasons, drafts nothing without approval |
| `meeting-follow-up/` | Turns notes or a transcript into decisions, owned action items, and the recap |
| `scheduling/` | Finds times across calendars and timezones, proposes before booking |
| `weekly-sweep/` | The once-a-week pass over open loops: silent when nothing needs the user |
| `record-verification/` | Verifies a claim, record, or report against its source before it is repeated or filed |
| `pr-state-verification/` | Reads a pull request's live state from the host before reporting it; every check run, not the rollup; merged is not live |
| `record-provenance-gate/` | Proves a documentary record belongs to the intended person and its source is independent before anything is asserted, merged, or published |
| `bulk-delete-gate/` | Classifies copies by folder context and builds a manifest before any bulk deletion; verifies from a fresh listing |
| `gated-build-verification/` | Recomputes a delegated build's gates from the artifacts, audits the harness, and closes each gate with an explicit verdict |
