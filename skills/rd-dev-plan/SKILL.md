---
name: rd-dev-plan
description: >-
  Turn a PRD, design, or sufficiently clear software change into an ordered,
  verifiable development plan. Use when the requested deliverable is task
  decomposition, dependency ordering, migration sequencing, or parallel work
  planning. Use rd-implement for code changes, and rd-delivery when asked
  to coordinate several stages or artifacts explicitly.
---

# rd-dev-plan

Deliver a plan another developer can execute from agreed inputs. Planning conclusions are proposed work and confer no execution, release, or external tracker authority.

## Workflow

### 1. Establish the planning basis

- Read the relevant requirements, designs, acceptance criteria, and repository rules. Confirm the current entry points, contracts and fastest relevant verification command. Name unresolved decisions that materially change work, compatibility, or testability. Plan independent portions even when one decision remains open.
- Identify what must stay stable for existing callers. Reuse an existing plan or task format. Group simple changes into a concise plan without a new artifact when the request permits.

**Completion criterion:** The work has a controlling input, an observable target, and bounded dependencies on open decisions.

### 2. Build a dependency-aware sequence

- Slice by observable behavior where practical. For each task, identify its scope and exit evidence, then mark its prerequisites. Separate tasks that can genuinely run in parallel from tasks sharing files, schemas, generated outputs, API contracts, data stores, fixtures, infrastructure, or an exclusive test resource. Plan a controlled integration point when separate changes converge.
- Choose contract-first sequencing when parallel consumers need an agreed interface. Schedule early verification of a risky assumption when its failure would invalidate later tasks. Keep increments runnable where possible, and state the temporary state and its exit condition where one increment cannot be independently used.
- When behavior or storage must migrate in stages, identify supported coexistence, deployment order, migration or reconciliation, verification points, and the boundary after which recovery needs a data restore or forward repair. Treat planned deploy or migration actions as future operations that require their own authorization.

**Completion criterion:** Each planned step has a reason for its position, and plausible shared-resource conflicts and transition risks have a plan.

### 3. Hand off an executable plan

- For substantial plans, give each task an identifier, requirement or design reference, affected boundary, dependencies, expected observable result and verification method. Mark each task ready, conditional, or blocked. State where the developer should recheck assumptions and when to stop or replan.
- Route future contract decisions to `rd-design`, current-state gaps to `rd-codebase`, code changes to `rd-implement`, and dedicated software test work to `rd-test`. Independent findings belong to the matching review Skill. Keep a plan-only request within planning scope, including when the plan lists code, test, tracker, or deployment actions.

**Completion criterion:** The first ready task is identifiable when one exists. If every task is blocked, the prerequisite or decision that can unblock work is explicit. Planned checks are distinguishable from executed evidence, and unresolved dependencies do not silently become approvals.
