# Architecture Decisions and Experiments

Consult this reference when an architecture choice materially affects multiple
consumers, will be costly to reverse, would be surprising without context, or
depends on a hypothesis that an experiment could test.

## Where to record a decision

- Keep a concise rationale, any material trade-off, and the decision's status
  in the owning proposal or design when that gives later readers enough context.
- For a requested ADR draft, use the existing project format and mark it as
  proposed. By default, create a separate durable ADR only within the
  authorized scope for a real trade-off that is hard to reverse and surprising
  without context. Follow the project's applicable ADR conventions and any
  governing delivery gate.

## Architecture decision record

- Identify the decision question, owner, constraints, and current status.
  Include the current approach as a candidate when it can meet the goal.
  Summarize materially different options using the same criteria and name
  the evidence that distinguishes the recommendation.
- Record the decision or proposed decision, the strongest counterargument,
  positive and negative consequences, and what would invalidate it. Link to
  the requirement, candidate comparison, evidence, and any superseded
  record. Keep proposed and accepted status distinct.
- Capture rationale that a later maintainer would need. Keep module contracts
  in `rd-design` and implementation sequence in `rd-dev-plan`.

## Experiment before commitment

- Name the one assumption most capable of changing the recommendation.
  Compare to the current baseline or another candidate under comparable
  conditions. Select the cheapest authorized observation that can distinguish
  the options, such as a compatibility probe or behavior prototype.
- Before collecting results, provide a success result, a result that could
  favor the baseline or a different candidate, and an inconclusive result.
  Give scope, environment, time or cost limit, stopping rule, and how to
  restore prior state. Use fixtures or an isolated environment where
  possible.
- State what each result would justify. A prototype of a migration may
  validate a representation conversion in isolation while leaving migration
  scale and live recovery unknown. Record observations only when a probe
  actually ran. Keep the next evidence step and wider adoption decision
  separate.
