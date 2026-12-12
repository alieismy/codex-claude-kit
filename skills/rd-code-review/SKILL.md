---
name: rd-code-review
description: >-
  Review code, diffs, pull requests, tests or executable configuration for defects and regressions.
  Use when an independent assessment of an implementation against its intent and engineering
  constraints is requested. Review document content with rd-doc-review. Route fixes to
  rd-implement, diagnosis of a specific observed failure to rd-diagnose, and
  dedicated software test work to rd-test.
---

# rd-code-review

Return findings first, then coverage, evidence gaps and a recommendation for the reviewed revision. Work read-only by default. A review request grants no permission to patch, post comments, approve a PR, merge or deploy.

### 1. Fix the review scope

- Pin the supplied change or source snapshot. For a PR, establish base, head and the intended comparison (often merge base to head). For local work distinguish index, working tree and relevant untracked files. Include only the requested scope. For a whole module without a comparison, assess current defects without attributing them to a change.
- Inspect the actual diff, affected callers, contracts, fixtures, tests, project rules and relevant checks. Record missing files, truncated ranges or mismatched CI revisions. Refresh affected conclusions if the target moves.
- Locate the governing requirement, acceptance example or issue. If missing, state which intent cannot be judged and continue with supported correctness checks. Route document content to `rd-doc-review` even inside a PR.
- Classify the reviewed scope as a feature, fix, contract change, behavior-preserving refactor, test or gate change, or assessment of existing code. Review mixed changes against the respective contracts. Use `rd-codebase` when the requested result is an architecture map or prospective impact analysis.

**Completion criterion:** the report can identify exactly what was examined, against which basis, and where comparison or intent remains unknown.

### 2. Trace intent and behavior separately

- **Requirements.** Map each affected acceptance criterion to the implementing path and observable outcome. Walk the substantive diff in reverse and check that new behavior, defaults, dependencies, removals, and gate changes have a basis in the authorized scope or are necessary to it. Look for omissions and behavior that satisfies the happy path while violating an exception. Preserve approved changes to the baseline.
- **Engineering.** Follow representative inputs from caller to state change and visible result. Follow a failure back to the caller. Check the relevant invariants across permissions, validation, concurrency, retry after unknown outcome, compatibility, error propagation, cleanup and resource use. Inspect UI state transitions when they carry an acceptance rule.
- Challenge the strongest suspected defect with surrounding guards, platform semantics, other callers and existing tests. Distinguish newly introduced, pre-existing and uncertain behavior. Separate enforceable project rules from design preferences.

**Completion criterion:** both axes have independent conclusions or a named evidence gap, and each candidate defect has a plausible trigger and an assessed counterexample.

### 3. Check whether the evidence could catch a regression

- Identify which assertion would fail on the suspected path. An old green result leaves the current run unknown. Without seeing the cases, leave their coverage unknown too. Check for mocks bypassing the changed boundary, expectations calculated by the implementation, weakened thresholds, skipped cases or evidence from another build.
- For a removed or weakened test, identify the behavior it independently checked, its boundary and conditions, and a retained check that still runs and can detect the same relevant regression. Similar text, runner name, or higher coverage can coexist with lost detection. Check distinct consumers, environment variants, serialized outputs or release gates when the deleted test covered them. Accept removal when an equivalent check still protects the contract or the authorized change explicitly retires it. A one-time result can describe the reviewed revision without providing ongoing regression coverage. Report an unsupported replacement as a coverage finding, with uncertainty where appropriate.
- Use safe, focused checks when appropriate and permitted. Inspect unfamiliar scripts before executing them. For review-only work avoid edits, external effects or running untrusted code. State when reasoning rests on source alone. A green build cannot establish a user journey.
- Example: if AC-7 requires one notification after a retry, a test checking only the final HTTP status misses duplicate sends. Trace the send and deduplication paths before alleging duplication. If the path is protected, report only a material coverage gap that remains.

**Completion criterion:** supporting and contrary evidence is tied to the assessed revision and its actual scope. A missing test alone has not been classified as a reproduced defect.

### 4. Report an actionable verdict

- Lead with material findings ordered by impact. Identify each as a behavior defect, scope or contract discrepancy, test coverage gap, or other supported risk. Give file and line or symbol, trigger, observed or inferred consequence, violated rule or criterion, severity rationale, bounded remedy and a discriminating check. Redact sensitive inputs.
- Use project severity levels. Otherwise distinguish blocking defects from non-blocking findings by impact, likelihood and recoverability. Keep uncertain risks and optional suggestions separate. Reconcile duplicate symptoms at their cause.
- Name the scope, tests run or omitted, residual risk and whether changes are needed, no blocking issue was found, or evidence is insufficient. Support a clean outcome without inventing work. If asked to fix too, preserve the review result and handle the authorized patch and retest separately. Author self-checks must remain labeled as such.

**Completion criterion:** a maintainer can reproduce or challenge each finding and understand what the recommendation covers without inferring approval or unobserved test results.
