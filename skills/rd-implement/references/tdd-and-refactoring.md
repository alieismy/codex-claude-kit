# Test-driven development and refactoring

## Test-first changes

1. Choose one observable example from the contract. Use the smallest public entry point that traverses the affected behavior. A duplicate submission needs two attempts through the same state owner. A single isolated call cannot demonstrate deduplication.
2. Write a test whose expected value comes from the requirement, a worked example or an independent reference. Prefer real collaborators when practical. Substitute a clock, remote dependency or other boundary when needed for control. Keep the behavior under test real. Assert call counts or order only when they express an obligation, such as charging once.
3. Run the test before implementing. Record the expected failure and the actual reason. Resolve fixture or import problems first. If the test is already green, check whether the behavior exists or the assertion misses the defect. Never alter the product just to manufacture a failure.
4. Make the smallest complete change for this example, rerun the test and check relevant neighbors. Repeat for the next behavior. If a simplification is warranted, separate it from the behavior change and verify again. When execution is unavailable, describe the intended checks and mark both observations unverified.

## Behavior-preserving simplification

Identify the costly decision, duplication or state transition that readers struggle to follow. Check callers, relevant decisions and the purpose of existing workarounds. Establish examples that pass on the old implementation. Apply one understandable change at a time. Combine rules only if they represent the same concept and change together.

Use the applicable comparisons on both versions.

| Change | What can differ with identical happy-path output |
|---|---|
| Removing an asynchronous wrapper or moving an await | Immediate throw versus a rejected promise, which handler sees the error, and whether cleanup finishes before completion. Exercise failure before and after suspension. |
| Reordering expressions, loops or guards | Evaluation count, short-circuiting and side effects before failure. Use an input that stops partway through. |
| Reusing an object or caching a result | Shared identity and mutation across calls. Mutate one returned object and observe the next caller when isolation matters. |
| Replacing a fallback condition | A valid zero, false or empty string may be treated as missing. Check each supported value against the absent case. |
| Moving resource operations | Acquisition, release, retry and transaction order on success, early exit and failure. Check externally visible effects. |

Report any intended change separately. If the proposed rewrite changes the contract or obscures the original constraint, retain the clearer correct version. Explain which comparisons ran and where equivalence remains uncertain.
