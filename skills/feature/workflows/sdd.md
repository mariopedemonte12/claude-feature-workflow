# Workflow: SDD (specification-driven)

Use it when the intent is clear, the expected behavior is predictable, technical uncertainty is low and existing architecture gives a reasonable direction. ⛔ marks a human gate: stop this feature and wait for the programmer (other features keep moving). Each gate is named `[gate: <name>]`; whether it stops depends on the feature's gate profile (`protocols/gates.md`): a gate that is off is handled as `protocols/gates.md` §When a gate is off describes. Integration and cleanup are hard stops (`protocols/gates.md` §Hard stops).

This workflow runs **per feature**. The steps below name roles; as orchestrator you delegate each one, and as executor you do them yourself except where `protocols/executor.md` §SDD as executor says otherwise. Every phase reads the skills classified for it (`protocols/skills.md`). For each delegation, the executor and standard model come from `SKILL.md` §4; the orchestrator chooses the actual model per task and logs it in `delegations.md`.

## Phase 1: Specification (orchestrator)

**1. Understand.** Start the intent record, `intent.md` in the feature folder (`templates/intent.md`), with the programmer's request verbatim as its *Original request*; when refinement ran (`protocols/refinement.md`), add its confirmed version 1, its statements and its *Refinement* section. From then on, append every statement of the programmer that changes the intent, asked or not, as an S-ID. At each gate with new statements, propose the new consolidated intent and consolidate on the programmer's confirmation, as the template's rules describe. Delegate broad inspection of the affected area to the Repository Analyst (existing behavior, constraints, conventions).

**2. Specify.** Brief the Specification Writer (`roles/spec-writer.md`) with the Request → Specification handoff. Relay its questions as `protocols/agent-questions.md` describes, append every answer to `intent.md` as a statement, and resume the same agent until it returns `STATUS: DONE`. Then check the draft against `knowledge/specification-guide.md`: every item has a source, no implementation details unless they are genuine external constraints, no invented requirements, every open question marked blocking or non-blocking. Ask the programmer for the feature's **criticality** (Critical / Standard) at the `intent` gate; when that gate is off, assess it from the evidence and record it. It determines whether mutation testing is mandatory and, for a Critical feature, the review level (`protocols/review-cycle.md` §Review levels), and a Critical feature outside `full` triggers the criticality stop (`protocols/gates.md` §Hard stops).

**Specialists.** From the skill index, check the specialists' signals against the request, the spec draft and the analyst's evidence (`protocols/skills.md`). The specialists active in the `spec` phase review the draft, and their questions join this gate.

**3. ⛔ Review** `[gate: intent, specialists]`. Present the matching specialists as facts (signals, phases, cost), and ask which run in which phases; record the choice. If the programmer activates `spec`-phase specialists only now, run them and bring back their questions before approval. Present a summary of the spec and its blocking questions; what refinement settled is not asked again. Resolve blocking ambiguity. Once the programmer approves, set the spec status to `Approved (YYYY-MM-DD)`; with the `intent` gate off, `Approved by agent (YYYY-MM-DD, gate intent off)`, and its blocking questions answered as `protocols/gates.md` §When a gate is off describes. An unapproved spec never feeds planning.

## Phase 2: Implementation

**4. Analyze.** Brief the Repository Analyst: architecture evidence, folder organization, affected components, integration points, conventions, existing tests, E2E tooling, quality tooling, build/test commands. Skip this if the orchestrator already holds enough evidence. If the project has no `.quality/` registry, run the bootstrap in `protocols/anti-pattern-registry.md` (⛔ `[gate: bootstrap]`; it may share the step 6 gate). As orchestrator, write the Specification → Planning handoff (`handoff-planner.md`, step 5).

**5. Plan and design the tests, in parallel.** As orchestrator: both are new, so you write each its own handoff, `handoff-test-designer.md` (Specification → Test design) and `handoff-planner.md` (step 4) (`protocols/context-handoff.md`); the plan stays out of the Test Designer's. Launch both in one message:
- the **Test Designer** (`roles/test-designer.md`), with the Specification → Test design handoff: it writes `testing-plan.md` from the approved spec alone, and never sees the plan;
- the **Planner** (`roles/planner.md`);
- every specialist active in the `test-design` phase, beside the Test Designer, adding its cases to `testing-plan.md`;
- after the Planner returns, every specialist active in the `plan` phase, adding facts to each option.

Relay the questions of either agent as `protocols/agent-questions.md` describes.

The Planner returns implementation options, or a single option with the excluded alternatives when only one is viable. If it returns questions (a spec gap, a constraint only the programmer knows), relay them and resume it as `protocols/agent-questions.md` describes before presenting options; an answer that changes the approved spec goes back to the Specification Writer as a spec change.

**6. ⛔ Decide** `[gate: approach, depth]`. With `approach` on and `depth` off, only the approach is asked; the depth items take their defaults and are reported.
- Check that the planner's output follows `protocols/decisions.md` (fix ordering or wording if needed) and present it.
- In the same gate, present the **testing plan** in summary: case counts per technique, the ACs each covers, any AC without a case, and the Test Designer's questions. The programmer approves it or asks for changes.
- In the same gate, settle verification depth:
  - **Critical feature:** mutation testing is mandatory, and so is the review level `protocols/review-cycle.md` §Review levels sets for Critical features. State this; do not ask.
  - **Standard feature:** ask whether to run mutation testing, with your recommendation, stating what it adds (what it can detect) and what it costs (time, tooling, possible new dev dependency). For review, **recommend** a level (R0 / R1 / R2) as `protocols/review-cycle.md` §Recommending the level describes.
- In the same gate, present the **plan-phase facts** of every active specialist next to each option, and re-check the specialists against the plan's files: one that now matches but was not chosen is offered again (`protocols/skills.md` §Activation).
- In the same gate, settle the **end-to-end harness** when the project has none for this surface: present what installing it involves (packages, browser downloads, containers) and the alternatives (a simulation harness, Blocked with its residual risk) as options. End-to-end testing itself is not optional for user-facing features; only how it runs is decided here.
- Record the decision in `decisions/` (`templates/decision-record.md`).
- Write `implementation-plan.md` (`templates/implementation-plan.md`) for the approved approach only, with a one-line mention of each alternative not chosen and the decision reference.
- Write the Planning → Implementation handoff when the Implementer is new.

**7. Implement.** Brief the Implementer (`roles/implementer.md`). It follows the code quality standard and reviews its own diff against the critic's checklist before the quality gate. It writes no tests (exceptions: `SKILL.md` §4, *Who writes tests*). If it reports that the plan is invalid or that a deviation is needed, that is a new programmer decision: ⛔ `[gate: approach]` present it (`protocols/decisions.md`), update `decisions/` and the plan, then resume. The implementer writes `reports/implementation-report.md` and, when the Tester is new, the Implementation → Testing handoff.

## Phase 3: Testing and validation

**8–11. Test.** Brief the Tester (`roles/tester.md`). It implements every case of the approved `testing-plan.md` as tests, then performs:
- functional testing (acceptance criteria, negative scenarios, error handling, integration, regression);
- end-to-end testing through the real entry point (`knowledge/e2e-testing.md`), with status Applied / Not applicable + justification / Blocked + explanation;
- evaluation of each black-box technique (Boundary Value Analysis, Fuzz, Symbolic/Concolic, Decision Table, Finite State Machine), with status Applied / Not applicable + justification / Blocked + explanation;
- mutation testing, if mandatory or decided at step 6;
- validation against the approved spec, in `reports/validation-report.md`, plus the Testing → Finalization handoff when `protocols/context-handoff.md` §Who writes it calls for one.

**Specialist audits.** Every specialist active in its `audit` phase runs as a clean agent, launched in parallel with the Tester and the first critic, and writes `reports/review/<name>.md` (`protocols/skills.md`). The built-in `security` specialist is mandatory for Critical features whose signals match. Audit findings go to the defects gate, merged and deduplicated with the critic's and the Tester's, and none is fixed automatically; a security audit Blocker is a hard stop (`protocols/gates.md` §Hard stops). After a finding is fixed, a **new** auditor of that specialist reviews only the fix diff.

**Review**, at the validated level, re-checked first against the real diff: what runs at each level, what runs in parallel with testing and what waits for the Tester, as `protocols/review-cycle.md` describes (§Review levels, §R2 · The cycle, §R1 · Single critic), including the stop when the round cap is reached with a Blocker or Major open and the commits left unreviewed (§Round cap). Critics follow `roles/reviewer.md`.

**Defects, discrepancies and discoveries.** ⛔ `[gate: defects, discoveries]` Present them to the programmer, including review findings that the cycle does not fix automatically and every discovery in `specification.md` §Discoveries. Each item states its relation to the intent (`protocols/decisions.md` rule 9). Fix now / accept as a known limitation / change the spec are options under the decision protocol; a fix that the programmer's words cover but the spec missed also updates the spec, which is stated as an effect, not as a disadvantage; a spec change also reaches the cases that depend on it before the Tester's next run (`roles/test-designer.md` §Decisions that cases depend on). Fixes go back to the Implementer with the defect IDs (the brief points to `roles/implementer.md` §Rules touched and verification), resumed with `SendMessage` or replaced through a relay as `SKILL.md` §4, *Reusing agents*, decides. The reproducing test is the Tester's failing test. Then the Tester, resumed or relayed as the same section decides, re-runs the affected tests, and, when the level runs a critic, a new clean critic on the fix diff, within the round cap (`protocols/review-cycle.md` §R2 · The cycle, *Stop when*; in EVO, per increment: §Rounds in EVO).

**Anti-pattern candidates.** ⛔ `[gate: candidates]` In the same gate (or before acceptance if there were no defects), present `reports/anti-pattern-candidates.md` as described in `protocols/anti-pattern-registry.md` §The learning loop, steps 3–4. Update the registry with what the programmer approves; approved rule automation goes to the Implementer.

## Phase 4: Finalization

**12.** Write `reports/final-report.md` from `templates/final-report.md`, using only evidence from the reports. Unverified items are reported as unverified. If the reports are large, a subagent may compile a draft (model chosen per `SKILL.md` §4); verify it before presenting.

**13. ⛔ Acceptance** `[gate: acceptance]`. The programmer decides final acceptance, after reviewing the decisions the agent took at gates that were off (listed in the final report) and the commits made after the last critic round, listed as unreviewed (`protocols/review-cycle.md` §Round cap).

**14. ⛔ Integration** (hard stop: `protocols/gates.md` §Hard stops). The feature's code and artifacts live on its worktree branch. Present how to integrate it as a decision (`protocols/decisions.md`), for example: merge into the target branch, rebase then merge, open a pull request, or leave the branch unmerged for now. Include the facts:
- uncommitted changes in the worktree;
- commits ahead of and behind the target;
- files changed by this feature that also changed on the target since the base (intersect `git diff --name-only <base>` run in the worktree with `git diff --name-only <base> <target>`);
- files that other in-progress features also change.

Execute only what the programmer chooses. Committing the feature's work on its branch is part of carrying out the chosen integration, never something done before the choice.

**15. ⛔ Cleanup** (hard stop: `protocols/gates.md` §Hard stops). After integration, or if the feature is abandoned, ask whether to remove the worktree and its branch. Removal destroys local state: do it only with the programmer's confirmation.

## Definition of done (ready for acceptance)

- [ ] Spec approved; plan approved (by the programmer, or by the agent at a gate that was off, recorded as *Decided by agent*).
- [ ] Implementation matches the approved scope; deviations recorded and approved.
- [ ] Relevant tests executed; every acceptance criterion evaluated with evidence (`protocols/documents.md` §A requirement that is its own criterion says what else counts as one).
- [ ] End-to-end testing has a status; every user-facing acceptance criterion has E2E evidence or a stated reason.
- [ ] Every black-box technique has a status with a justification.
- [ ] Quality gate passes on the feature's changes, or each remaining violation is reported with a decision reference.
- [ ] Anti-pattern candidates presented and the registry updated with the approved ones.
- [ ] Mandatory or decided mutation testing performed; review run at the validated level, with its round log.
- [ ] Regressions evaluated.
- [ ] Decisions documented; limitations and risks reported; no blocking issue concealed.
- [ ] Final report complete; `state.md` updated.

Code being written, or tests passing, does not by itself make a feature done.
