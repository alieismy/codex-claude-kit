# Test scenarios

## Exploratory checks

State the behavior at risk, entry point, isolation and stopping condition. Start from a known valid input. Break one rule while satisfying the others, then explore a plausible sequence such as navigating away during a save. Record the shortest repeatable path. Distinguish a confirmed contract violation from surprising behavior without an agreed expectation. Report unvisited branches when the time or coverage limit is reached.

## Rendered UI and accessibility

Match the design to a build, role, viewport, input method and relevant states. For a dense list, try long content, empty results, delayed data, partial results and failures. Check which action remains reachable, whether controls overlap, how focus returns, and what state survives retry. Capture just enough redacted evidence per material difference. A design preference alone is advisory.

Separate static inspection, keyboard interaction and named browser / assistive technology observations. A visible focus style in source does not establish the focus order or what a screen reader announces. If only a screenshot is available, limit the finding to visible layout in that frame.

## Contract and integration checks

Use one source for each expected field, type and behavior. Design representative success, empty or error examples as the scope requires. Define what the substitute and real provider can each establish. Run and compare the selected cases only when execution is requested and authorized. An empty array can validate the empty case while exercising zero item assertions. Include a known non-empty case and assert cardinality before checking item fields. For required persistence or external delivery, use an observation at the receiving boundary. If a requested verification cannot run because the receiver is unavailable, preserve the substitute result and mark the dependent verification blocked.

## Regression and intermittent behavior

Choose an input that distinguishes the previous failure from the intended behavior. Capture the original result where possible and repeat on the candidate build. Compare isolated and suite execution when order, timing or shared state may matter. Record seed, data, order, attempts and failing observations when relevant. A successful retry leaves the earlier failure in the report. Stop repeating a deterministic failure without a changed input or a new hypothesis. Escalate unexplained causes with a minimal reproducer.
