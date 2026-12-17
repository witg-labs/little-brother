# Handoff Template (standard for every delegated implementation prompt)

Write every brief from this template. It merges Given/When/Then acceptance criteria and a staged execution protocol with hard verification gates. Stage 1 stops only on a blocker, never for routine plan approval: delegated agents run async.

---

## 0. Preflight (complete BEFORE delivering any prompt)

The brief is filled out only after every box checks. A prompt that fails preflight does not ship.

- [ ] **Exhaustive done-definition:** every fix list in the brief is defined by a search or enumeration over the whole target, never by sampled examples. If the brief lists examples, it also states the search that proves nothing else remains, and that search output is an acceptance criterion.
- [ ] **Boundaries from evidence:** the in-scope file list comes from inspecting the actual code, not from memory of similar tasks.
- [ ] **Fresh baseline:** main SHA, main CI state, and baseline test counts in the header were checked within 24 hours of delivery and carry a timestamp.
- [ ] **Model tier fits the work:** mechanical and contained work goes to the fast tier; algorithmic or judgment-heavy work goes to the strong tier. The fast tier never gets algorithmic work. If a previous run on this branch already burned 2 fixup rounds, escalate the tier before writing the prompt (fixup cap, section 5).
- [ ] **Timebox set:** the header states the run timebox for this tier (section 4, Stage 2 checkpoint rule).

---

# TASK BRIEF: [Feature / Fix Title]

> **Repo:** `[owner]/[repo]`
> **Branch:** `[feat|fix]/[short-slug]`, created from main @ `[main SHA]`
> **Target Model:** [name the model in every prompt; match the tier to the work]
> **Auditor / Gate:** [who verifies]
> **Status:** Draft / Ready for Agent
> **Baseline at brief time:** main CI [green/red], full suite baseline [N passed / N skipped], production build [SHA or n/a]

---

## 1. Objective & Scope

### Goal
[1-2 sentences: what this implementation must achieve, and why.]

### Boundaries & Scope Limits
- **In Scope:**
  - [Item 1]
  - [Item 2]
- **Out of Scope (Do NOT Touch):**
  - Do not modify files outside this list: `[explicit file list]`
  - Do not introduce new external dependencies without explicit authorization.
  - Do not alter authentication, schema models, or reference data outside the listed files.
  - No PR, no merge, unless the header says otherwise. The human merges after the auditor verifies the diff.

---

## 2. Technical Context & Constraints

- **Stack:** [your stack, stated exactly. Name what it is NOT, if a generic template would guess wrong.]
- **Relevant Existing Files:**
  - `[path]`: [what lives there and why it matters]
- **Architectural Rules (standing, every brief):**
  - [Your invariants. State them as rules a builder can check, not aspirations.]
  - [Example shape: "All processing of user data stays client-side. No remote transmission."]
  - [Example shape: "No synthetic data: fixtures use real published examples only."]

---

## 3. Acceptance Criteria & Test Requirements

The task is complete only when every box passes deterministically:

- [ ] **AC-1:** Given [context], when [action], then [observable result].
- [ ] **AC-2:** [Edge case: Given / When / Then.]
- [ ] **AC-3:** Test coverage added or updated at `[test path]` covering AC-1 and AC-2.
- [ ] **AC-4:** Type check / lint passes with 0 errors: `[command]`.
- [ ] **AC-5:** Full test suite: no failures, and no regressions against the baseline counts recorded in the header: `[command]`.
- [ ] **AC-6:** [Brief-specific forbidden-pattern search returns nothing. Show the search output in the report.]

---

## 4. Agent Execution Protocol (Stop-and-Report Rules)

Execute in stages. Do not bypass stages.

### Stage 1: Assessment & Strategy
1. Read the affected files and locate the relevant imports before writing code.
2. Outline the plan in 3-5 bullet points in your working notes.
3. **STOP AND REPORT** only if you hit unexpected complexity, a missing dependency, or a conflicting pattern. A routine plan does not need approval; proceed.

### Stage 2: Implementation & Tests
1. Implement within the declared file boundaries only.
2. Add or update test coverage matching the acceptance criteria.
3. Run local verification with the commands named in section 3.
4. **Two-attempt rule:** if a test still fails after two genuine iteration attempts, STOP AND REPORT with the failure output. Do not invent mocks, do not delete or weaken failing assertions to pass CI, do not improvise scope.
5. **Line-ending check before commit:** repo standard is LF. If a diff shows a whole-file change for a small edit, the editor flipped LF to CRLF. Normalize and re-check the diff before committing.
6. **Checkpoint push + timebox:** for any run expected to exceed 45 minutes, commit and push a checkpoint to origin at the midpoint so a restart loses nothing. Set timeboxes by tier in the header. If a run passes its timebox with no push to origin, the default advice is kill it and restart clean from the last pushed state.

### Stage 3: Handoff & Git Push (Completion Contract)
1. `git status` shows only intentional modifications.
2. Commit with a Conventional Commit message: `feat(scope): ...` / `fix(scope): ...`, explaining why and how, not just what.
3. Push to origin. **No pushed branch = not complete.** A completion report without a branch URL is rejected.
4. Emit the handoff summary required by the Completion Contract (append it to this brief).

---

## 5. Auditor Checklist (The Gate)

Run `tools/verify_branch.sh` first (origin check, full file list, CRLF scan, forbidden-pattern search, dependency detection), then judge its flags.

- [ ] Branch exists on origin BEFORE diffing. If not, stop and report; do not verify a local-only branch.
- [ ] Enumerate the commit's FULL changed-file list first. Does the diff stay inside the brief's bounded file list?
- [ ] Line endings: any CRLF flips or whole-file diffs on small changes?
- [ ] New dependencies introduced? (Y/N; unauthorized = send back)
- [ ] Data integrity: fixtures and data use real examples, no synthetic stand-ins.
- [ ] Tests included, green, and at or above the baseline counts recorded in the brief header.
- [ ] CI green, including a pre-check that main itself is green before any merge session.
- [ ] Preview deployment healthy, where the project has one. A failed preview blocks merge, including dependency-update PRs.
- [ ] After merge: production verified live (version/build check). Merged is not live until confirmed. Record both the merge SHA and the production build SHA; the item is not done until both exist.

### Fixup cap and tier escalation

- Maximum **2 fixup rounds** per branch at the same model tier.
- Round 3 does not exist at that tier: the next prompt escalates one tier, and the brief header says so.
- If the escalated run also fails verification, the branch is parked and the auditor reports the blocker instead of writing another fixup.
