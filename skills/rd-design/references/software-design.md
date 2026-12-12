# Software Modules and Contract Migration

Use the existing SDD (software design document) structure if it can express
the necessary contracts. Link to architecture decisions and the authoritative
source for current behavior.

## Module responsibilities

- Trace the affected public entry point to rules, owned data, outbound
  dependencies, and visible results. State which module owns each invariant,
  state transition, and failure decision. Name other readers and writers.
- For each boundary, capture what a caller needs to know to use it correctly:
  input and output, failure modes, ordering, compatibility, and material timing
  or resource obligations. Find the smallest supported entry point that can
  observe a change. Include concrete states or contract examples where a
  prose summary leaves competing interpretations.
- Compare putting affected behavior in an existing module, introducing a new
  owner, or using an adapter when the choice changes coupling or data ownership.
  A boundary earns its cost when it centralizes a real rule, separates
  independent change, or isolates an existing platform or integration
  dependency. Test whether callers would need to duplicate knowledge if the
  boundary disappeared.

## Changing a contract people already use

- Pin the old contract and consumers. Distinguish source-field compatibility
  from behavioral compatibility. Compare defaults, constraints, ordering,
  error semantics, and side effects where relevant. Include the effect of
  the change on timeout and retry behavior.
- Record which consumers and versions can coexist. Specify the source of
  truth during transition, any explicit representation conversion, and how
  partial progress or disagreement is detected and reconciled. Design a
  migration or adapter only where mixed versions or stored data require it.
- State cutover criteria and retirement conditions. Define what rollback can
  restore after each relevant change and which data or side effects would
  need reconciliation. If a step cannot be reversed, identify the limit and
  the recovery path. A version bump alone leaves these questions open.
- Tie each changed contract to an upstream requirement and to observations
  that distinguish old-client behavior, new-client behavior, and failure or
  partial migration. Hand the contract to `rd-dev-plan` for sequencing when
  requested. Preserve the distinction between a specified check and evidence
  obtained by running it.
