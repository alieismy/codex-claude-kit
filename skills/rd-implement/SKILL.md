---
name: rd-implement
description: >-
  Implement an authorized software feature, behavior change, refactor, or bug fix
  from a PRD, design, ticket, or sufficiently clear request. Use when the primary
  result is working code and developer verification through normal entry points.
  Includes test-driven development (TDD) and behavior-preserving code simplification.
  Use rd-dev-plan for planning only and rd-diagnose for diagnosis only.
  Independent review and software testing have separate workflows.
---

# rd-implement

Deliver the smallest complete code change that satisfies the authorized behavior, with evidence from its actual entry points. A small, clear request can go directly to implementation. Scale planning and verification with the impact of the change.

## Workflow

### 1. Establish the implementation contract

- Read the controlling requirement, ticket, or request and any design, interaction specification, and engineering rules that constrain it. Keep the existing requirement or acceptance identifiers. Use the supplied format and level of detail for traceability.
- Classify the change by what must become observable and what must stay stable. A feature adds behavior, a bug fix corrects a named deviation, a behavior change revises a contract, and a refactor preserves it. For a mixed request identify the authorized changes and the preserved behavior separately. Use `rd-codebase` when the requested result is a current-state or impact report, and `rd-dev-plan` when it is an implementation plan.
- Inspect the current worktree, normal entry points, callers, relevant contracts and tests. Find which existing command can quickly run the affected check. Preserve unrelated work and identify behavior the change must keep.
- Turn each material criterion into an observable expected outcome at a public boundary. Where sources disagree, identify the specific conflict and its effect. Ask only for decisions that change intended behavior, scope, or material risk. Continue independent work and use stated, reversible assumptions where these suffice. A formal PRD or design approval is needed only where the task or project requires it.

**Completion criterion:** The in-scope outcomes, affected boundaries, and any decision that limits implementation are identifiable from the controlling inputs and actual code.

### 2. Implement and verify in small increments

For test-first work or simplification, apply the relevant part of [Test-driven development and refactoring](references/tdd-and-refactoring.md). When TDD is requested, start with a failing behavior check. When preserving behavior, establish a passing baseline first.

- For multi-part work, choose a thin, usable path that exercises the feature through its normal entry point. Use contract-first sequencing when independently developed parts share an interface. Probe a material uncertainty first when it can invalidate the implementation. Keep each increment testable and track unfinished connections explicitly.
- Reuse the repository's components, patterns, and dependencies. Include affected callers, configuration, contracts, migrations, and fixtures when the feature needs them. Follow established trust-boundary validation and authorization. Keep observable contracts through refactors, including output, errors, side effects, and ordering. State any intentional compatibility or migration effect.
- For a bug fix, capture the symptom at the affected boundary and seek a small regression check that fails for the intended reason before changing behavior. If the cause is materially uncertain or the symptom is intermittent, use the relevant diagnostic steps in `rd-diagnose` where they help. For new logic, use a failing check followed by the smallest passing implementation when that loop provides useful signal. If the initial failure cannot be captured, state the gap and verify the fix through the closest feasible path.
- Run targeted tests or direct checks after the affected increment. Exercise the normal entry point and the most material error, boundary, or regression paths. Use the project's applicable gates for the final diff. Avoid weakening assertions, timing bounds, coverage gates, or expected results to make a run pass. Investigate failures against the current change and prior behavior before classifying them.
- Keep local build, automated tests, end-to-end observation, and target-environment acceptance distinct. Record the command or concrete action, scope or environment, and observed result. A passing check covers only the paths it exercises. Record skipped, blocked, or unverified coverage and its cause.

**Completion criterion:** Each delivered increment works through its normal entry point to the extent demonstrated by the recorded checks, and unresolved failures or unverified behavior remain visible.

### 3. Hand off the change

- Trace each material criterion forward to changed behavior and checks, then trace each material part of the diff back to an authorized outcome, required integration, or verification. Account for a necessary supporting change. If something falls outside the task, preserve unrelated edits and separate your own incidental changes from the intended patch.
- Summarize what changed, which checks ran and what they showed, and the remaining risks, limitations, or decisions that affect use.
- Use `rd-requirement` for unresolved product requirements or PRD ownership, `rd-design` for material software contract decisions, and `rd-ui-ux` for interaction or visual design decisions. Implement against the applicable decisions already supplied.
- Route independent diff findings to `rd-code-review`, document findings to `rd-doc-review`, and a dedicated test plan, test implementation, execution or acceptance deliverable to `rd-test`. Developer checks belong in implementation and can be reused as evidence where their scope is adequate.
- Keep Git mutations, deployment, changes to external systems, and cross-stage orchestration within the authorization the user provided. Use `rd-delivery` when the user explicitly requests orchestration.

**Completion criterion:** The handoff identifies what changed, which criteria and paths the evidence covers, and what remains to decide or verify.
