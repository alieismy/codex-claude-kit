# Development Plans, Test Plans and Reports

For an independent assessment of a test document, use the section below.
For development plans, use the remaining sections.

## Test plans and reports

- For a plan, trace the material criteria to cases, prerequisites, inputs and observable expectations. Check whether a plausible regression could pass undetected, including a missing side effect or an assertion over an empty fixture.
- For a report, match each conclusion to the tested build, environment, actual observation and evidence. Keep mock results, prior runs, blocked checks and unexecuted cases distinct. A gap can invalidate a pass without proving a product defect.
- If a blocked check is marked as passed, report the unsupported verdict and include the blocker in that finding. Claim that the report omitted the blocker only if the relevant text establishes the omission.
- Give a bounded correction and the evidence needed for re-review. Use `rd-test` for requested test design, automation or execution and `rd-code-review` for an independent assessment of test code.

## Development plans

Review the plan against the current scope, governing requirements and design,
and any established implementation constraints. Use `rd-dev-plan` to draft or
revise a plan when that work is requested. Keep review findings and suggested
bounded changes separate from execution.

### Evidence and alignment

- Resolve the target scope, inputs, and approval or draft status. Sample
  important acceptance criteria in both directions. Each one needs a
  relevant work item and planned observation. Each material behavior change
  needs a source, decision, or explicit scope assumption. Keep preparatory
  tasks such as fixture setup by their purpose.
- Check material dependencies against available evidence. Identify the
  controlling contract, prerequisite and authorizing decision for tasks
  involving shared interfaces, migrations, production data, or external
  systems. A planned check is evidence that verification was described.

### Execution quality

- Follow a representative path through the plan. Check whether the first
  increment can deliver or verify a useful behavior, whether its inputs are
  available in time, and whether a downstream task can start before a
  prerequisite is decided or verified.
- Ask what can be observed at each material exit or handoff. Inspect data,
  environment, access, affected callers, independent reviews, and recovery
  steps when relevant. Review backward compatibility and change sequencing
  when old and new consumers may coexist.
- Identify the smallest change that makes a deficient plan actionable.
  Challenge commitments measured only by activity, such as waiting for a
  task marked complete with no evidence or owner. Keep different completion
  signals for implementation, independent review, software test outcomes,
  and production approval.
