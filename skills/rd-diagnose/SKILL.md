---
name: rd-diagnose
description: >-
  Investigate a specific software failure, flaky behavior, or suspected
  regression. Use when the requested result is a reproduction, root-cause
  diagnosis, or evidence needed to distinguish causes. Route an authorized fix
  to rd-implement, a general current-state map to rd-codebase, and independent
  retest or software acceptance to rd-test.
---

# rd-diagnose

Produce a diagnosis that names the observed symptom, bounds the possible causes, and states what would confirm or falsify the conclusion. A diagnosis request authorizes investigation within scope. A product fix requires its own authorization.

## Workflow

### 1. Preserve the symptom and build a feedback loop

- Pin the target revision, environment, input, timing and relevant state. State expected and observed behavior, first known bad and last known good when available, and the effect on users. Preserve minimal redacted evidence.
- Choose the fastest isolated path that reaches the failing behavior and detects the exact symptom. Start with a relevant test, normal CLI or API call, browser interaction, or controlled replay. Verify the target assertion was reached after setup. When direct access is unavailable, give an authorized operator the minimum steps, input, and redacted observations to return, such as the build, timestamp and visible failure. Continue with available evidence and state the missing observation.
- For intermittent failures, record occurrences and attempts under named conditions. Compare bounded runs while controlling relevant order, concurrency, seed, time and shared state. Preserve both failing and passing attempts. Treat inconsistent results as evidence about those conditions.

**Completion criterion:** The symptom is pinned to runnable evidence or a concrete reproduction gap, with target failures and diagnostic setup failures separated.

### 2. Test competing explanations

- Keep the original reproducer. Remove or vary one input, action or condition at a time, and keep each reduction only if it preserves the same symptom. Compare with a working case and trace the difference to the responsible branch, state transition, dependency or environment. Use revision bisection only with known good and bad endpoints, a reliable verdict, and a safe way to run intermediate builds. Report a first bad revision across the interval only when the evidence supports a single good-to-bad transition. Otherwise report the transition found and the unexamined ranges. Mark unbuildable or inconclusive revisions separately.
- For material uncertainty, name the plausible competing causes, each prediction, and the cheapest discriminating observation. Use fewer hypotheses when the evidence already rules them out. Check a suspected cause against counterevidence, such as an alternate caller, a guard, a configuration difference, or a previous build.
- Use existing readouts first. When a temporary probe is necessary and authorized, tie it to one prediction, isolate it from shared state, tag it for cleanup, and record its provenance. For a performance regression, establish a comparable good and bad baseline under equivalent work, inputs, workload and measurement conditions. Compare variability and use a targeted profile, trace or query plan where needed to locate the measured difference.
- Before excluding a cause from log counts or missing events, check coverage, sampling, the time window and cross-layer correlation. One recorded request at one gateway leaves gaps if traffic can bypass it. For a write with an unknown outcome, reconcile by business key before considering any replay.
- Separate the trigger, underlying defect or condition, and propagation path. Mark a cause confirmed only to the extent that the observation distinguishes it from the meaningful alternatives. Leave static inference or correlation as a hypothesis when causal evidence is missing.

**Completion criterion:** The diagnosis explains which evidence supports or weakens each material cause and which uncertainty remains unresolved.

### 3. Deliver the diagnosis and verification handoff

- Report the target, exact replay steps and observed output or failure signature, confirmed or likely cause with evidence pointers, ruled-out alternatives, remaining unknowns, and next discriminating check. For a prospective repair, identify a regression assertion at the affected boundary and the expected observation after repair. Preserve failed attempts that matter for replay.
- For an authorized retest, check the minimized reproducer and the original scenario on the candidate build. Report each result or gap. Remove in-scope temporary probes and report any remaining instrumentation or cleanup needed.
- Leave product code and persistent settings unchanged during diagnosis-only work. When the user has also authorized repair, preserve the diagnosis record and use `rd-implement` for the change. Use `rd-test` for a requested test deliverable or independent retest. A proposed repair or passing unrelated check does not prove that the reported failure is resolved.

**Completion criterion:** Another developer can repeat the diagnosis or tell exactly what prerequisite and observation are still needed, and repair evidence is reported separately.
