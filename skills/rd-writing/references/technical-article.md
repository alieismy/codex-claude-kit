# Technical Article Mode

Use for explanatory technical articles and white papers whose main purpose is understanding, evaluation, or informed adoption.

## Recommended Structure

1. Literal topic or decision-relevant title
2. Executive answer or abstract
3. Problem and scope
4. Mechanism or architecture
5. Evidence, examples, or comparative analysis
6. Strongest counterargument and limitations
7. Practical implications or recommendation
8. Sources and unresolved questions

Explain mechanisms before recommendations. For products, libraries, AI tools, and infrastructure, keep version, environment, capability layer, security, and operational constraints visible. Label constructed examples as examples.

## Explain a Technical Judgment

Use the reader's question to select the details that matter. Connect an architectural claim to a specific component, state transition, or measurement. Distinguish what the implementation allows, what happened in a particular run, and what the evidence supports in the target environment. When a headline reports a result from one test, name the test context there. If the qualification is too long, use the reader's question as the headline.

If several factors changed together, state which effect the comparison cannot isolate. Distinguish a rewrite from advice on a decision.

- When only rewriting supplied material, leave new proposals out of the copy. Offer them separately only if editorial suggestions are in scope.
- For a decision question, give the recommendation, its basis and the comparison that could change it, even in a short opening. Respect any limits on proposals. Ground a suggested check in the supplied variables and specify what to hold constant and what to measure. Keep the author's account separate from new advice. Use neutral wording such as “A useful comparison would…” unless the author actually proposed it. Only describe a plan as approved or completed with supporting evidence.

When explaining an architecture, follow one concrete input across the relevant boundaries. Show how a constraint drives a design choice, which downstream behavior changes and what readers could observe if the explanation were wrong. For an AI tool, distinguish a model's suggestion, the host's permission check, the tool call and its verified effect.

Preserve the author's documented observations, mistakes and reasons for changing their mind. When condensing a passage, keep the attribution for a decisive observation or objection. Check who first made the claim, who flagged the problem and who revised the explanation. If the material is a synthesis, present it as such. Never invent firsthand experience.

If a paragraph could fit any article on the topic, try reading without it. Would the reader lose a definition, context, a method, a step in the argument or a warning needed to interpret the result? Keep what serves that purpose. Replace generic commentary with a relevant observation, example, objection or change of mind from the sources, or cut it. If the argument still needs evidence, identify the gap outside the draft.

**Example.** Fewer jobs start after a dispatch limit changes. Did the dispatcher throttle starts, or did fewer jobs arrive? Compare arrivals, queue depth, and starts over matching intervals. If the queue grew while arrivals held steady, lower demand alone cannot explain the drop. Check whether the dispatcher actually enforced the limit.
