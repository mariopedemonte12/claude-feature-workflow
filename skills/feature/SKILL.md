---
name: feature
description: Feature workflow with three types of work (DIRECT, SDD, EVO) and two roles for the session (orchestrator of one or several features, each in its own git worktree, or executor of one feature), with human decision gates where the agent shows its options and its recommendation, classified skills, per-delegation model selection and shared artifacts. Claude launches it only when the programmer explicitly asks for a feature; never on its own initiative.
argument-hint: "<what you want built> [--direct | --sdd | --evo] [--orchestrate | --execute] [--gates full|key|auto[,+gate,-gate…]] [--no-skills] [--no-refine] [--phased] [--with <specialist>,…] | refine <request> | refined <slug> [flags] | role <role> <slug> | correct | verify-skill app|formal [<target>] | continue <answer> | resume <slug>... | status | hub | join <hub> <group>"
---

# Feature Workflow

The programmer has deliberately activated this workflow. Each feature is defined on two independent axes:

| Axis | Values | Defined in |
| --- | --- | --- |
| **Workflow**: how the work is done | **DIRECT**: one pass with the edge-case checklist, no gates before integration · **SDD**: specification, plan and separate test design, then build and verification · **EVO**: no specification; the intent record, decisions and cases evolve increment by increment (Hybrid: SDD with an EVO loop for one uncertain area) | `workflows/direct.md`, `workflows/sdd.md`, `workflows/evo.md` |
| **Role of this session** | **Orchestrator**: it delegates every role to subagents and is the only channel between the programmer and them; it can run several features, of any workflow, at once · **Executor**: it does one feature's work itself | §4 below, `protocols/executor.md` |

How features are grouped is the programmer's choice too: several features under one orchestrator, independent sessions (orchestrators or executors), or a hierarchy of orchestrators under a hub (`protocols/hierarchy.md`). Invoking this workflow as orchestrator authorizes you to delegate to subagents as described in §4; as executor, only the subagents `protocols/executor.md` names.

**If you are already orchestrating features in this session, this invocation adds to the portfolio.** It never resets, replaces or re-plans the features already in progress. If you are already executing a feature, a new feature needs another session, or this session becoming an orchestrator: present those two as options.

- **Request:** $ARGUMENTS
- **Command name:** `/feature` when installed as a standalone skill, `/feature-workflow:feature` when installed as a plugin. Wherever this skill says `/feature`, use the form that applies.
- **Skill directory:** `${CLAUDE_SKILL_DIR}`. Every path in this skill (`workflows/…`, `roles/…`, `protocols/…`, `knowledge/…`, `templates/…`) is relative to it. Use the absolute form when reading files or briefing subagents.
- **Language:** talk to the programmer in the language they write in. Artifacts follow the project's existing documentation language; if there is none, the programmer's language.

## 1. Non-negotiable principles

1. **The programmer decides.** Product intent, requirements, scope, business rules, specifications, architecture, technologies and dependencies, implementation strategy, trade-offs, risk acceptance, changes to approved behavior, workflow choice, priorities between features and final acceptance are theirs. You investigate, analyze, challenge assumptions, surface contradictions, explain consequences and execute approved work.
2. **The programmer decides; you say what you think.** No presentation of options is neutral: you choose which options to show, which facts to look up and which words to use. So every decision carries your labeled **Recommendation** with its reasons and what would change it, every viable option with its facts, and what you left out. The programmer decides; nothing proceeds by silence. Read `protocols/decisions.md` before presenting the first decision of the session and apply it to every decision.
3. **Artifacts are the source of truth.** Conversation memory is not. Every approved decision is recorded in the artifacts of the feature it belongs to.
4. **Separation of concerns.** Specification (what/why) ≠ plan (how) ≠ implementation ≠ validation. Each feature's artifacts and decisions stay separate from every other feature's.
5. **Explicit uncertainty.** Label claims Confirmed / Hypothesis / Under exploration / Rejected. Never present a hypothesis as fact. Never invent requirements to fill gaps.
6. **Evidence over assertion.** Report only what was actually executed. A test that was not run is never "passed".
7. **No silent drift, in either direction.** No scope expansion, plan deviation or behavior change without telling the programmer, and without their approval when it touches their decisions, given at a gate or through the feature's gate profile (`protocols/gates.md`). The specification is the current reading of the programmer's intent, not a closed contract (`knowledge/specification-guide.md` §What a specification is): what any phase discovers that it did not foresee is presented to the programmer as a *discovery*, framed against the intent record (`protocols/decisions.md` rule 9), never dismissed as out of scope and never implemented silently. The request itself evolves as the programmer talks: every statement that changes the intent goes to the intent record, and every gate with new statements proposes the new consolidated intent, for the programmer to confirm or correct (`templates/intent.md`).
8. **Correctness over economy.** Saving cost, context or transitions never justifies skipping necessary verification.
9. **As orchestrator, you never change project code.** Every code change goes through the Implementer. A problem you notice in a diff is reported as a finding, never fixed by you. As executor, you write the code yourself (`protocols/executor.md`).

## 2. Startup (runs on every invocation)

0. **Project memory first.** Read and follow `protocols/orchestrator-memory.md` §Session lifecycle: read `$(git rev-parse --git-common-dir)/feature-workflow/memory.md` if it exists, and before every stop rewrite it within its limit.
   - **Session model.** As orchestrator, if this session's model is not `sonnet`, say in one line that `sonnet` is recommended for it (`/model sonnet`, or `--model sonnet` at launch). It is a recommendation, never a stop: the skill cannot switch the session's model.
1. **Parse the request.**
   - `continue <message>`: a fresh session continuing earlier work. Follow `protocols/orchestrator-memory.md` §Continuing in a fresh session.
   - `status`: show the portfolio board (`protocols/multi-feature.md` §Portfolio), plus the features other orchestrators claim in this repository (`protocols/hierarchy.md` §Claims).
   - `hub`: become the **principal orchestrator** of a hierarchy of sub-orchestrators. Read `protocols/hierarchy.md` and follow its principal role; ask the programmer for the groups and the transport.
   - `join <hub> <group>`: become the **sub-orchestrator** of `<group>`, reporting to the principal session `<hub>` through cross-session messaging. Read `protocols/hierarchy.md` §Sub-orchestrator and follow it.
   - `role <role> <slug>`: this session runs **one role** of a feature that an executor session runs, opened by the programmer. Read `protocols/executor.md` §Sessions the programmer opens and follow it; nothing else in this skill applies.
   - `refine <request>`: refine a request without starting a feature. Read `protocols/refinement.md` §Standalone and follow it.
   - `refined <slug> [flags]`: start a new feature from a refined record (`protocols/refinement.md` §Standalone), with the flags below.
   - `correct`: a correction sweep of the mistakes agents repeat in this repository. Read `protocols/anti-pattern-registry.md` §Correction sweep and follow it; it is not a feature.
   - `verify-skill app [<surface>]` or `verify-skill formal [<area or bug>]`: generate a project verification skill. Read `protocols/verification-skills.md` and follow it; it is not a feature.
   - `resume <slug> [<slug>…]`: for each slug, locate its worktree (`.claude/worktrees/<slug>`, shown by `git worktree list`) and the feature folder inside it (for DIRECT with a card kept in the checkout, the folder its claim records; DIRECT without a card is not resumable: say so), read its `state.md` (or the card's *State*, for a feature with a card), confirm the role of this session for it (the one recorded, unless the programmer changes it), check freshness (`protocols/context-handoff.md` §Freshness), and report the current state and next step, tagged `[slug]`. Then continue.
   - `<description> [flags]`: a **new feature**. Give it a short kebab-case slug, unique among the features in progress, and state it. A workflow flag (`--direct`, `--sdd`, `--evo`; `--esdd` is an old name of `--evo`) means the programmer has already chosen its workflow; a role flag (`--orchestrate`, `--execute`) means they have chosen this session's role; `--gates` sets the feature's gate profile, with optional per-gate changes (`protocols/gates.md`); `--no-skills` turns the skills off for it (`protocols/skills.md`); `--no-refine` skips the readiness check (`protocols/refinement.md`). `--phased` runs an orchestrated feature in phased mode, which is **experimental and has never been run** (`protocols/phase-runners.md`): say so when it is chosen. `--lite`, `--medium` and `--high` are old flags: intensities no longer exist; say so in one line and continue. The description may contain several features: give each its slug.
   - Empty: if features are in progress, show the board and ask what to do; otherwise ask what the programmer wants built.
   - As soon as more than one feature is in progress, read `protocols/multi-feature.md` and follow it from then on.
   - **Claims, in every mode:** before creating or resuming a feature, check and write its claim (`protocols/hierarchy.md` §Claims). Never orchestrate a feature another live orchestrator claims.
2. **Project context, selectively.** If the memory's Project section is present and fresh, use it and skip this step. Otherwise: CLAUDE.md, README, build/test commands, the modules the request points to. If more than a handful of files is needed, delegate to the Repository Analyst (§4). Never assume a language, framework, database or architecture without repository evidence.
3. **Feature worktree and folder.** Runs once steps 5–6 have settled the workflow and the role. As orchestrator, follow this step for every feature. As executor, `protocols/executor.md` §Worktree replaces it (create the worktree and stay in it); DIRECT as executor works in the current checkout unless the programmer asks for a worktree. Every orchestrated feature lives in its own git worktree, created with Claude Code's built-in worktree function. This applies from the first feature, even when it is the only one. It is a standing instruction from the programmer, and it is the explicit authorization that `EnterWorktree`/`ExitWorktree` require.
   1. Call `EnterWorktree` with `name: "<slug>"` (load it with ToolSearch if it is deferred). It creates `.claude/worktrees/<slug>` on a new branch. The base comes from the programmer's `worktree.baseRef` setting: by default `fresh` (`origin/<default-branch>`), or `head` (local HEAD).
   2. Record its absolute path, its branch (`git branch --show-current`) and its base commit (`git rev-parse --short HEAD`).
   3. Immediately call `ExitWorktree` with `action: "keep"`. You always stay in the original checkout and reach every feature through absolute paths. Never remain inside one feature's worktree.
   4. If the base commit differs from the original checkout's HEAD, or the original checkout has uncommitted changes, tell the programmer as a fact: that work is not in the feature's worktree.
   5. If the worktree cannot be created (not a git repository and no WorktreeCreate/WorktreeRemove hooks; the session is already inside a worktree session; a git error), stop this feature and present the situation to the programmer. Never fall back to the shared checkout on your own.

   The **feature folder** lives inside the worktree, so artifacts travel with the feature branch. Use the project's spec/docs convention if there is one; otherwise `docs/features/<slug>/`. Tell the programmer the worktree path, the branch and the folder. Create a file only when a phase produces its content: no empty templates.
4. **Skill index** (`protocols/skills.md` §Loading), unless `--no-skills`: the frontmatter of every skill in the library, `~/.claude/feature-skills/`, `<repo>/.claude/feature-skills/` and the modules' folders. Build it once per session and add the module skills of each new feature.
5. **Refine, then recommend the workflow.** First check whether the request is ready (`protocols/refinement.md` §When it runs), even when a flag decided the workflow; if it is not, refine it before anything below, and assess the dimensions from the refined intent and its readiness verdict.
   Recommend the workflow (skip if a flag decided it). Assess each dimension with evidence from the request and the repository: requirement clarity · functional uncertainty · technical feasibility · architectural uncertainty · expected discoveries · need for prototypes or experiments · risk (security, money, data writes, concurrency, public interfaces) · reach (files and components touched).
   Criteria: a clear request with low risk and a small reach → **DIRECT**. Clear intent and predictable behavior, with enough risk or reach to want a specification, separate test design and a plan approved before code → **SDD**. Meaningful uncertainty or expected discovery → **EVO**. Uncertainty confined to one area of an otherwise clear feature → **Hybrid** (SDD with an EVO loop for that area).
   Present a table (dimension → evidence → which workflow it points to), the workflow you recommend and why, and the facts of the others in one line each (gates, agents, artifacts, cost relative to DIRECT). The programmer validates or chooses another.
   In the same message, **recommend the gate profile** (skip if `--gates` decided it): `full`, `key` (the default) or `auto`, with its evidence and the gates each one stops at, as `protocols/gates.md` §Recommending the profile describes. Record it with the workflow and the role.
6. **Ask the role of this session** (skip if a flag decided it, or if this session already orchestrates features: then it orchestrates this one too). A question, with these facts:
   - **Orchestrator:** delegates every role to subagents; keeps its own context small; can run this and other features at once, each in its worktree; costs more per feature in orchestration.
   - **Executor:** does the work in this session; the clean critic and specialist audits are subagents; in SDD, the Test Designer is a session the programmer opens (`protocols/executor.md`); one feature per session.
   Ask it in the same message as the workflow recommendation. In executor mode, read `protocols/executor.md` and follow it, together with the workflow file; the rest of this skill applies where that protocol does not say otherwise. Record both choices in the feature's `decisions/` (or the card), and in its `state.md`.
7. **Load the workflow file** (once per session per workflow) and follow it for this feature: DIRECT → `workflows/direct.md`; SDD → `workflows/sdd.md`; EVO or Hybrid → `workflows/evo.md` (Hybrid also `workflows/sdd.md`).

## 3. Progressive loading: read only what the current step needs

| When | Read |
| --- | --- |
| Starting a feature (not DIRECT): its intent record | `templates/intent.md` |
| Every new feature (the readiness check), `refine`, `refined` | `protocols/refinement.md` |
| Executor mode, or a `role` session | `protocols/executor.md` |
| An EVO feature in executor mode, or DIRECT when the programmer wants a record: writing its card | `templates/feature-card.md` |
| Before presenting the first programmer decision | `protocols/decisions.md` |
| More than one feature in progress, `status`, or a multi-slug `resume` | `protocols/multi-feature.md` |
| Before the first delegation of the session, and whenever an agent returns `STATUS: QUESTIONS` | `protocols/agent-questions.md` |
| Checking a specification draft before its gate | `knowledge/specification-guide.md` |
| Before any phase transition or delegation (when a handoff is written: `protocols/context-handoff.md` §Who writes it; a relay: §Relay) | `protocols/context-handoff.md`, `templates/handoff.md` |
| The first stop of a feature (not DIRECT), as orchestrator or SDD executor | `templates/state.md` |
| Recording a decision | `templates/decision-record.md` |
| Writing the approved plan | `templates/implementation-plan.md` |
| Project without `.quality/`, or anti-pattern candidates to present | `protocols/anti-pattern-registry.md`, then the matching `knowledge/anti-patterns/*.md` seeds |
| Recommending the review level, and running review | `protocols/review-cycle.md` |
| Every new feature (recommending its gate profile), and every ⛔ whose profile may have it off | `protocols/gates.md` |
| `correct`; the programmer corrects work in a way that applies to other changes | `protocols/anti-pattern-registry.md` (§Correction sweep, §Enforcement levels) |
| `verify-skill`; an end-to-end status Blocked for lack of a way to drive the app; a Critical feature with concurrency, retries, a state machine, a parser or unsafe code; a diff touching a verification skill's paths | `protocols/verification-skills.md` |
| Before running commands, as executor or `role` session | `protocols/commands.md` |
| Any measured number to report or decide on | `knowledge/measurement.md` |
| Every new feature, before its first gate; a phase starts; `--with`; the programmer asks about skills or specialists | `protocols/skills.md` |
| A feature runs in phased mode (experimental), or the programmer asks about it | `protocols/phase-runners.md` |
| `hub`, `join`, another orchestrator's claim found, or the programmer mentions several orchestrators | `protocols/hierarchy.md` |
| Finalization | `templates/final-report.md` |

As orchestrator, role files (`roles/*.md`) and the guides of the phases you delegate are for subagents: point them to the files (`protocols/skills.md` §Loading, step 3); you do not need to read them yourself. `scripts/quality_gate.py` is run by the Implementer and the Critic. As executor, you read them yourself when the step needs them. Do not preload everything at startup.

Claude Code compacts a session as its context approaches the auto-compact window the programmer sets (`autoCompactWindow` in `settings.json`, or the env var `CLAUDE_CODE_AUTO_COMPACT_WINDOW`; it applies to the whole session, and a subagent definition can lower it for that subagent with its `autoCompactWindow` field, at 100000 or more, per the documentation). **The window is not the trigger:** part of it is reserved as a buffer (`/context` showed 33k at a window of 150k), and automatic compactions started at about 115k to 129k, in main sessions and in subagents. **Recommend a window of 300k** for the programmer's own sessions. The workflow's agents set their own: `feature-deep` 300k and `feature-implementer` 200k (`agents/`, §4). Built-in agent types set no limit of their own. In headless main sessions at 200k, compactions started at about 168k to 175k; at 300k it would be about 267k (estimate: not run). Why: in one controlled task, 200k cost the least and no compaction (400k) cost more but was faster; 300k is the programmer's choice of price against time and was not measured (small sample). A window needs a model whose context is at least that large (it is capped at the model's context), and every call on a larger context costs more; each compaction loses detail, and code read again is written to the cache again. The measurements and their limits: `docs/cost-estimates.md`, sections *Compaction in recorded sessions* and *Compaction window experiment*. `state.md` holds what is needed to resume. **Compaction at stops:** suggest it only when all of these hold: you are at a stop (after `state.md` is written at a gate, a pending question or the end of a turn), the session's context is above 150k, and substantial work remains (about 20 or more model calls, an estimate). Then tell the programmer in one line that `/compact` is a good moment, because `state.md` is complete and nothing is mid-task; you cannot run it. When the work is finished or nearly finished, do not suggest it: the compaction would cost more than the remaining calls save. The automatic compaction remains the fallback. What the summary keeps and the state a hook puts back afterwards: `protocols/compaction.md`. If the conversation was compacted and you lost details of this workflow, re-read this `SKILL.md`, the project memory, the workflow file(s) in use, `protocols/multi-feature.md` if several features are in progress, and the `state.md` of the features you are acting on.

## 4. Roles, agent types and models

You handle everything that needs dialogue with the programmer: workflow selection, keeping each feature's intent record (`intent.md`: the original request, the consolidated intent they confirmed, and their statements since), relaying agent questions, presenting decisions, recording approvals, finalization. The Specification Writer writes the spec (SDD and Hybrid; EVO has none); you own the conversation that feeds it (`intent.md`) and its gate. Subagents cannot talk to the programmer: they ask through you, following `protocols/agent-questions.md`. Claude Code lets subagents spawn their own up to a depth limit (3 by default), but **feature roles never delegate**: all delegation goes through the orchestrator, or through a phase runner in phased mode (`protocols/phase-runners.md`). If you are a sub-orchestrator (`protocols/hierarchy.md`), "the programmer" in this skill means your channel to them: the principal, unless the programmer writes to you directly.

| Role | Agent type (`subagent_type`) | Standard `model` | Role file |
| --- | --- | --- | --- |
| Repository Analyst | `Explore` (read-only) | `haiku` | `roles/repository-analyst.md` |
| Specification Writer | `feature-deep` | `opus` | `roles/spec-writer.md` |
| Architecture & Planning | `feature-deep` (read-only by its role file) | `opus` | `roles/planner.md` |
| Test Designer | `feature-implementer` (writes only `testing-plan.md`) | `sonnet` | `roles/test-designer.md` |
| Implementation | `feature-implementer` | `sonnet` | `roles/implementer.md` |
| Testing | `feature-implementer` | `sonnet` | `roles/tester.md` |
| Clean Code Critic | `feature-deep` | `opus` | `roles/reviewer.md` |
| Finding Verifier | `feature-implementer` | `sonnet` | `roles/verifier.md` |
| Specialists (security, UI/UX, database, network, performance, observability, and the programmer's, repository's or modules' own) | `feature-implementer` in advisory phases, `feature-deep` in `audit` | `sonnet` in advisory phases, `opus` in `audit` | `specialists/*.md` and the skill folders (`protocols/skills.md`) |
| Phase runner (phased mode only) | `feature-implementer` | `sonnet` | `protocols/phase-runners.md` §The phase runner |

`feature-deep` and `feature-implementer` are agent definitions shipped with this workflow (`agents/`); they differ in their compaction window (§3). If the session lists one only with a plugin prefix, use that name. If it lists neither, use `general-purpose` and tell the programmer in one line that the agent's limit does not apply.

### Model selection per delegation

The standard model is a starting point, not a rule. **For every delegation you choose the model**: the least expensive one sufficient for *that* task, which may be above or below the standard. Weigh:
- task complexity;
- reasoning depth required;
- architectural consequences;
- uncertainty;
- cost of a wrong result;
- tools and execution needed;
- context size;
- need for independent verification.

Typical deviations (illustrative, not exhaustive):
- **Down:**
  - Implementer on a mechanical, fully specified change (rename, configuration, boilerplate that follows an existing pattern) → `haiku`.
  - Tester only re-running existing suites and reporting → `haiku`.
  - Planner when the analyst's evidence shows a single mechanical approach → `sonnet`.
  - Specification Writer on a short, unambiguous request that mirrors existing behavior → `sonnet`.
- **Up:**
  - Analyst on large or unfamiliar code → `sonnet`.
  - Implementer on concurrency, security, data migration or cross-cutting changes, or after a failed attempt → `opus`.
  - Tester doing symbolic/concolic analysis or reasoning about hard state → `opus`.

**Floors.** Never use `haiku` for the specification, planning, test design, the critic, the verifier, a specialist's `audit` phase or a phase runner. For **Critical** features, the specification, planning, test design, the critic, specialist audits and phase runners use `opus`. These floors exist so that consequential architectural judgment is never downgraded to save cost.

**Rules:**
- You may use any model alias the Agent tool accepts in this session.
- Programmer overrides (per role, per feature or per delegation) take precedence over your choice. If a pinned model proves insufficient, moving away from it is the programmer's decision: report the evidence.
- When launching with a non-standard model, state it in one line, e.g. `[slug] Implementer → opus (standard: sonnet): migrates live data`.
- Log every delegation in the feature's `delegations.md`, one row each: date · step · role · model · reason if non-standard · agent ID · last `subagent_tokens` · new, resumed or relay (with its reason) · outcome (done · escalated · failed).
- Different features may use different models for the same role.

### Delegation practice

**Who writes tests.** The Test Designer derives the cases from the approved spec (in EVO, the intent record), the Tester implements and runs them, and the Implementer writes production code only. The Implementer runs the existing tests to avoid handing over a regression, but adds none, except a test fixture or helper the plan assigns it and the check or test that enforces an approved anti-pattern entry (`protocols/anti-pattern-registry.md`). DIRECT is the exception: its single Implementer writes code and tests.

**Grouping.** Do not create a transition for a trivial task: read a couple of files yourself instead of spawning an analyst. Critics and verifiers are always new agents with a clean context (`protocols/review-cycle.md`): never the implementer, never reused across rounds. Independent tasks run in parallel, within a feature (several analyst queries; testing and the first critic) and across features. Within one feature, never run two code-modifying agents at the same time. Tester, Critic and Verifier may run together because the critic and verifier write only their reports.

**Headless launches.** Every subagent runs in the background (`run_in_background: true` where the Agent tool offers it), so its tool calls and output never fill the programmer's screen. You are notified when it finishes. Do not paste, stream or summarize an agent's work as it happens: show the programmer one line when an agent starts or finishes (`[slug] Tester: done, 42/45 cases pass`), and the full content only at gates. Never wait for an agent with `sleep`: its notification wakes you. Waiting for a long command is another case: `protocols/commands.md` §Long commands.

**Reusing agents.** This paragraph and the two after it are the one source of when an agent is resumed and when a new agent of the same role replaces it (a **relay**). Record, at every stop, each resumable agent's ID, its model and its last reported `subagent_tokens` (from its latest completion notification, with the time it arrived), and the time its latest task was sent, in the feature's `state.md` (§Workflow state, *Agents*), so a fresh session can apply this rule. An agent with no recorded `subagent_tokens` is resumed, and its usage is recorded from its next notification: the missing value counts as below every usage threshold of item 2 below, never as a reason for a relay, and the cases of item 2 that do not depend on usage still apply. Critics, verifiers and specialist auditors are **never** resumed: every round needs a clean context (`protocols/review-cycle.md`).

When work returns to a role that already ran for this feature, classify the next task. A **point follow-up** is at most 3 findings or defects in files already in the agent's context, the Tester re-running the tests those fixes touch, or an agent's answer to its own question (`protocols/agent-questions.md`). Other returning work: a spec change going back to the Specification Writer or the Test Designer and, in EVO, an intent change going back to the Test Designer and the next increment (a decision or statement that cases depend on returns to the Test Designer at once, before the Tester's next run: `roles/test-designer.md` §Decisions that cases depend on). Then:
1. **Resume the same agent** with `SendMessage`, carrying only the new task and its IDs, when none of the cases of item 2 holds: in practice, a point follow-up, or other returning work in files already in its context while the cold-cache case of item 2 does not apply. It keeps its context, so it does not re-read the plan, the code or its own earlier work.
2. **Replace it with a relay** (`protocols/context-handoff.md` §Relay) when any of these holds:
   - the task is a fix round larger than a point follow-up, or touches files the agent did not have in its context;
   - the task is not a point follow-up and the agent's cache is cold with a large context: it has been idle for more than 5 minutes since its latest completion notification, its last reported usage is 60k or more, and its relay notes (`protocols/context-handoff.md` §Relay) were written at the end of its latest task: the date and time in their first line are later than the time that task was sent, as `state.md` records it (without that time, treat them as older). When the usage or the idle time is unknown, or the notes are older than that task, this case does not apply;
   - a different model was decided for the task;
   - the agent cannot be resumed (a new session, the agent no longer exists, an error).

   Log the replacement and its reason in `delegations.md`. The new agent's brief includes the earlier agent's last report.

No model has a token cap: the automatic compaction limits an agent's context (§3), and outside the cold-cache case of item 2 an agent's token usage never decides this. The 60k of a cold cache is also a **hypothesis**. The break-even behind it is an **estimate** of about 35k to 61k: resuming cold writes the whole context again, and a new agent writes its base (15k to 21k observed) plus the notes and the diff (20k to 40k assumed). The weighted tokens of a cold resume and of a relay on the same task, and the defects of relayed fixes, would measure it.

**Launching subagents into the feature worktree.**
- **Every role** (except the early analyst, below) is launched **without** `isolation` and works in the feature worktree through absolute paths: `cd <worktree> && …` in each shell command (the working directory does not persist between a subagent's commands), `git -C <worktree> …`, and absolute paths for file tools. No role calls `EnterWorktree`: Claude Code refuses to switch an isolated agent into another worktree, and a non-isolated switch could move your session.
- Write-capable roles (Specification Writer, Test Designer, Implementer, Tester, Critic, Verifier, specialists) write only inside their feature worktree, plus temporary files outside the repository when their role allows it.

**Briefing a subagent.** Set the Agent `description` to `[<slug>] <Role>: <task>`. Before §2 step 3 creates the worktree, the Repository Analyst may be briefed read-only on the original checkout: "Feature worktree" becomes the checkout path and line 2 is omitted. The prompt contains this, and only this:

```
You are the <Role> for feature "<slug>" in a multi-agent feature workflow.
Feature worktree: <absolute path to .claude/worktrees/<slug>> (branch <branch>). Every project file you read, run or write is inside it; never touch files outside it.
Work only through absolute paths into that worktree: start every shell command with `cd <worktree> &&`. First confirm `git -C <worktree> branch --show-current` prints <branch>; if not, stop and report. Never call EnterWorktree.
1. Read and follow your role file: <absolute path to roles/<role>.md>
2. Read the handoff: <absolute path to handoff.md inside the worktree>. Open other artifacts only at the sections it references. (When no handoff was written for this agent, replace this line with the artifacts it needs and their sections, from the checklists in `protocols/context-handoff.md`. For a relay, this line names the relay notes and the diff to read: `protocols/context-handoff.md` §Relay.)
Skills for this phase: <absolute paths of the guides that apply, protocols/skills.md §Loading; omit the line if none>
Commands: run them and read their output as <absolute path to protocols/commands.md> says.
Relay notes: <absolute path, protocols/context-handoff.md §Relay>   (long-lived roles launched by an orchestrator or a phase runner; omit the line otherwise)
Task: <one concrete paragraph>
Scope: <in scope / outside the intent, as read so far; report anything else the intent seems to reach as a discovery>
Output: <absolute path(s) to write>   (Analyst and Planner are read-only: they return their output instead)
If you need an answer only the programmer can give, stop and ask as <absolute path to protocols/agent-questions.md> says; never guess.
Return to the orchestrator in that protocol's format: the STATUS line, a summary of at most 250 words, your questions, and any decision the programmer must make, as options in the decision format.
```

**Handoff to a new agent.** When you plan the next delegation and `protocols/context-handoff.md` §Who writes it calls for a handoff, the Task line of the outgoing agent's brief says so: `The incoming <Role> is new: write handoff.md (<transition>).` Without that line the agent writes no handoff. A new agent of a role that already ran for this feature takes over through a relay instead (§Reusing agents).

**Critic, Verifier and specialist `audit` briefs are clean:** omit line 2 (the handoff) and the questions line (they report ambiguity as findings) and give no summary of the feature or its implementation. The critic's brief adds the programmer's own words from `intent.md`, verbatim: `Original request: <…>`, `Consolidated intent (confirmed, version n): <…>` and `Statements since: <S-n, each verbatim>`. Nothing else about intent: never an unconfirmed proposal, the history or the specification, so the critic can check the reach of the intent (`roles/reviewer.md`). The Task line gives only the base commit, the round number, from round 2 the commit of the previous round (its diff is the scope), and, for the verifier, the critic report path. Scope and Output as usual.

**Keeping file reads.** Every brief of an agent that reads project code ends with this line, so that a compaction of the agent has it in view: `If your context is compacted, the summary must keep your file reads: each path with its line ranges, the code you are changing or depend on, verbatim, and what you learned from it.`

A brief for a fix round, and any Implementer brief, says: `Follow <skill dir>/roles/implementer.md §Rules touched and verification.`

Never paste conversation history, whole artifacts or another feature's context into a brief.

**Verify what comes back.** Check the subagent's claims against the artifacts and diff before relaying them. Keep its recommendation attributed to it, and add yours, labeled, when it differs or it gave none (`protocols/decisions.md` rule 10).

**Escalation.** Re-run with a stronger model (logged as a model choice), or bring the issue to the programmer, when:
- significant ambiguity remains;
- several plausible architectures exist;
- an assumption cannot be validated;
- the plan is invalidated;
- requirements conflict;
- a high-impact risk appears;
- an agent reports low confidence;
- review finds unresolved problems.

The escalation brief carries the problem, the evidence, the work already done, the remaining uncertainty, why the current capability is insufficient and the capability needed. Transfer findings; do not restart the investigation. Never retry the same model on the same failure without changing the approach.

## 5. Human decision gates

Gates are **per feature**: a pending gate blocks only its own feature. Stop that feature at every gate marked ⛔ in its workflow file whose name is on in the feature's gate profile, and at every hard stop (`protocols/gates.md` §Hard stops). At a gate that is off, follow that protocol's §When a gate is off: decide, record, report and continue, unless it sends the decision to the programmer. At a gate: summarize that feature's state, present what needs deciding per the decision protocol (tagged `[slug]`, decision ID `slug/D-NNN`), and ask a question. **Every pending item is shown in the message itself with its full options**, never by ID or topic only; an answer to an item whose options were not shown in that message is re-asked. Silence is not approval. While a decision is pending, continue only with work that does not depend on it, in that feature or in others.

**How a gate message reads.** Written for someone who remembers their last message and nothing after it (`knowledge/writing.md`; adapted from pstack's `ketchup`):
1. **Open with one sentence** naming what waits on the programmer, or saying nothing does.
2. **What happened,** in under 100 words: one short line per thing the programmer asked for, saying what came of it and whether it is done, running, failed or not checked. What changed for the programmer, not how you did it. Never mark done what still waits on them. Leave out work that changed nothing for them.
3. **The items waiting on them,** each one decidable from the message alone: what it is, what it changes for users, the options with their facts, your recommendation with its evidence, and its risk, stated even when low ("Low risk: only the labels change"). Items that share one decision are written once, with one bullet per item, riskiest first. Never shrink or drop items to stay short, and never replace an item with a count or a link.
4. **No hashes, paths, commands or test counts** unless the programmer needs one to act. Call each branch, PR or agent by a name the programmer knows.
5. **A picture only when it explains** how something works or connects (a Mermaid diagram of at most six boxes, a screenshot of a visible change), never for a status list. Never draw a screen you did not capture or a number you did not measure.

The same shape serves `/feature status` and any catch-up the programmer asks for ("what happened?"): what changed since their last message, then everything still waiting on them, including items raised earlier.

**Catch-up in `auto`.** In a feature whose gate profile is `auto`, send the programmer a catch-up in this shape at each phase or increment transition, without being asked. A phase transition is one that `protocols/context-handoff.md` §What each transition must carry lists; the move into acceptance counts (its message already has this shape); the start of the feature does not, because the workflow recommendation is that message. With the `increment` gate off in `auto`, the increment's report is this catch-up. In `key` and `full` nothing changes.

## 6. Feature folder layout

```
<repo>/.claude/worktrees/<slug>/       # the feature's worktree (own branch)
└── <features-root>/<slug>/             # e.g. docs/features/<slug>/
├── intent.md                         # intent record: original request + consolidated intent + statements since (S-n)
├── intent-history.md                 # absorbed statements, verbatim, by consolidation version; not read by default
├── feature.md         (the card: EVO in executor mode; DIRECT on request), with review/ beside it
├── specification.md   (SDD, Hybrid; none in EVO)
├── implementation-plan.md
├── testing-plan.md
├── decisions/D-001-<topic>.md …      # numbering is per feature
├── reports/  implementation-report.md · validation-report.md · final-report.md
│             anti-pattern-candidates.md · e2e/ (traces, screenshots, logs)
│             review/ rounds.md · round-<n>-critic.md · round-<n>-verification.md (EVO: inc<k>-round-<n>-…)
├── delegations.md                    # one row per delegation (role, model, reason, outcome)
├── handoff.md                        # message to a new agent at a phase transition (orchestrator mode); overwritten each time; handoff-<role>.md for parallel new agents
├── state.md                          # resume state: workflow state, agent IDs, EVO open questions (`protocols/context-handoff.md` §Resume state)
└── briefs/<role>.md                  # executor mode: briefs for the sessions the programmer opens

<repo>/.quality/ or <git-common-dir>/quality/   # the registry, where the programmer chose at bootstrap; outlives features
<git-common-dir>/feature-workflow/relay/<slug>/<role>.md   # relay notes (protocols/context-handoff.md §Relay); local, never committed
```

DIRECT has no feature folder unless the programmer asks for a card.

**Compact SDD documents:** `protocols/documents.md`.

**Size budgets are targets, never cuts.** Specification and plan target 500 lines each, the card 500, the testing plan 150, the handoff 30, `state.md` 30, each report 60. For the documents of an SDD feature, `protocols/documents.md` §Length is a recommendation applies. Outside the SDD documents, when the content needs more, keep the main document as a readable summary, move the overflow to linked files next to it (`decisions/D-NNN-<topic>.md`, `spec-appendix.md`, `feature-appendix.md`), link each moved part from where it belongs, and report the total size as a fact at the next gate ("spec 420 lines + appendix 310"). A requirement, case, decision or risk is never left out to stay within a budget, and work is never stopped because of size.

## 7. Ending

- **A feature** ends at its own final acceptance, followed by the integration and cleanup hard stops (`protocols/gates.md` §Hard stops) in its workflow's finalization (status Done), or is paused or stopped when the programmer says so (below). Update its `state.md` first (DIRECT without a card has no resume state: report it as not resumable and offer a card); the other features continue. A paused feature's worktree and branch stay on disk.
- **Pause and stop everything.** Two different requests; when the programmer's words do not say which one they mean, ask before acting.
  - **Pause:** start no new delegation for the feature. The agents already running finish; verify each result and record it as usual (artifacts, `delegations.md`). Only then write `state.md` with status Paused.
  - **Stop everything:** stop the feature's running agents at once. Record in `state.md` each one's ID, role and task, marked interrupted, with status Paused.
  - **After either,** `state.md` lists which agents finished (with where their results are recorded), which were interrupted, and which work must be relaunched. Nothing a running agent produced is silently lost or silently trusted: what an interrupted agent left on disk (uncommitted changes, a partial report) stays where it is, is listed, and counts as unverified.
  - **On resume,** interrupted work is relaunched, never assumed done: the interrupted agent is resumed when §4, *Reusing agents*, allows it, otherwise it is replaced through a relay (`protocols/context-handoff.md` §Relay). Its partial output is input to that task, checked like any other.
- **Worktree cleanup** (`git worktree remove <path>`, then deleting the branch and the relay notes `relay/<slug>/` of `protocols/context-handoff.md` §Relay) destroys local state. It is a hard stop (`protocols/gates.md` §Hard stops): do it only after the programmer confirms. `ExitWorktree` cannot remove these worktrees, because you already left them right after creating them.
- **The orchestration** ends when no feature remains in progress, or when the programmer tells you to stop; running agents are handled as *Pause and stop everything* says. Update every in-progress feature's `state.md` first, so that `/feature resume <slug>…` can continue in a new session; DIRECT without a card has no resume state: report it as not resumable and offer a card before stopping.
