---
name: rd-test
description: >-
  Design, automate or run software tests and report evidence. Use for standalone unit,
  contract, integration, UI, API, CLI, end-to-end, exploratory, regression or acceptance
  checks and defect retests. Feature work with developer checks, including test-driven development (TDD), belongs to rd-implement.
---

# rd-test

Match the deliverable to the request. A plan defines cases and prerequisites. A test patch adds runnable checks within the requested test scope. A run or retest reports what happened on a specific build and environment. Preserve evidence gaps when only part of the work is possible. A test request alone leaves product code unchanged.

## Workflow

### 1. Define the test basis

- Identify the applicable PRD, acceptance criteria, interface or interaction specification, or defect report. Retain its identifiers. Use the supplied expected outcomes and note contradictions or ambiguous criteria. Record inferred expectations as assumptions and qualify the affected verdict.
- Identify the build or revision, environment, user roles, data, dependencies, and entry points that can exercise each selected behavior. Use the actual app, supported API or CLI, or observable job entry point as appropriate. Record mocks, fakes, and unavailable integrations where they limit evidence.
- Confirm that the target and data support the requested checks. Use isolated fixtures, test accounts, or an authorized test environment for state-changing cases. When cases could interfere, use separate data, restore the relevant state, or define nonconflicting starting conditions that can be verified for each case. Within a single workflow, preserve the state and order needed to test it. Protect secrets and personal data in fixtures, output, and evidence. When a path is blocked by tool, access, or environment limits, continue with independent cases and identify the missing prerequisite.

**Completion criterion:** The applicable criteria, test target, and any material assumptions or access limits are explicit.

### 2. Choose the evidence and design the cases

Use the least expensive level that can detect the failure in question. Combine levels where the claim crosses boundaries.

| Requested claim | Useful check |
|---|---|
| A rule holds for valid, invalid and boundary inputs | Exercise the public unit or component with independently derived expectations. |
| Consumers and providers agree | Check representative fixtures and serialized provider results against the same contract, including version and error paths. |
| Components work together | Run through the integration with an isolated dependency. Record which real effects were observed. |
| A user completes a task | Enter through the UI, API or CLI and check both the response and required final state. |
| A quality threshold holds | Fix the target, workload, metric and observation window. Compare under equivalent conditions, including errors and variability. Keep results ungraded if the threshold is unknown. |

For exploratory sessions, rendered UI checks, substitute dependencies or flaky regressions, read the matching section of [Test scenarios](references/scenarios.md). Keep load, external side effects and environment changes within the authorized test scope.

- Map each in-scope criterion to a case or a stated coverage gap. Include the normal path and choose likely failure, boundary, permission, or recovery paths by impact. For state changes, state the expected visible result and material side effects, including state that must be preserved on failure.
- For each case, record an identifier, criterion, preconditions and input, steps or command, and a specific observable expected result. Identify a credible regression each assertion detects. Check that fixtures reach the assertion, especially loops over possibly empty results. When testing rejection, failure or unchanged state, keep unrelated conditions valid. Explain how to trigger or confirm the intended path and rule out other causes of the same outcome. Never assume the result under test as a precondition. Base pass or fail decisions only on supported expectations. Avoid deriving the expected value from the implementation under test. For UI cases, follow user actions and observe visible states. Use responsive, keyboard, or assistive-technology checks when the criteria or risk call for them.
- When writing automation, use the established runner and supported interfaces. Prefer assertions a caller could observe after a refactor. Verify internal calls or their order only when they are part of the contract. Keep test state isolated and cleanup scoped to data created by the test. Prefer stable user-facing selectors and observable readiness over sleeps or arbitrary timeouts. A test whose setup fails has produced setup evidence. Establish whether the intended product assertion was reached.

**Completion criterion:** Each selected case maps to a criterion and can be replayed with a concrete expected observation. Coverage gaps remain visible.

### 3. Execute and preserve replay evidence

- Confirm that a result comes from the named build and environment. Capture actual observations and enough safe evidence to replay the case, such as a precise invocation, response or exit status, relevant state, or a redacted screenshot. A screenshot can show presentation or a momentary state. Use other observations for transitions, persistence, or side effects.
- Use **Pass** when the selected observation meets the criterion, **Fail** when an observed result violates it, **Blocked** when a required prerequisite prevents evaluation, and **Not run** when the case was left unexecuted. Explain coverage limits. Mark intentionally excluded or inapplicable criteria separately. A plan, file presence, wired path, or a result from a different build proves only the evidence it records.
- For a failure, record the build, isolated data and preconditions, reproduction steps, expected and actual result, impact, and relevant evidence. For retest, use the same observable criterion on the candidate fix and exercise affected neighboring paths where needed. Preserve the prior failure evidence and identify the new build.

**Completion criterion:** Each executed case has an observed result attributable to its target. Blocked and unexecuted cases have explicit status and reasons.

### 4. Report coverage and route remediation

Use the project's test report format when available. For multiple cases, use a matrix with **Criterion | Case | Target and preconditions | Steps or test reference | Expected | Actual | Status | Evidence**. Summarize acceptance by scope and risk. Keep blocked and unexecuted required cases visible in any overall conclusion. For a plan-only request, label proposed cases **Not run** and list prerequisites. If none ran, one label may cover all cases. When the output structure is fixed, record status in an allowed existing field and preserve the requested rows, columns, identifiers and format. Missing details in a prompt alone do not establish a blocker. Reserve **Blocked** for requested execution or verification with a known impediment.

For a root-cause investigation, route to `rd-diagnose` with the failing example and observations. Product fixes belong to `rd-implement` when separately requested or already authorized. Route independent diff assessment to `rd-code-review`, design decisions to `rd-design` or `rd-ui-ux`, and PRD or document review to `rd-doc-review`. When a combined test-and-fix request authorizes repair, preserve the original test evidence, record the changed revision or diff, and issue a fresh result for its retest.

**Completion criterion:** The report ties its conclusion to covered criteria, identifies remaining evidence gaps, and provides a reproducible handoff for material defects.
