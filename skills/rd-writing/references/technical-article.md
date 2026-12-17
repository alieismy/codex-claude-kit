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

When a comparison informs a decision, give the reason for the recommendation in the same passage. If several factors changed together, state which effect the comparison cannot isolate. Even in a short opening, explain how to distinguish competing explanations. Say what to hold constant, compare, or measure. Describe a suggested check as approved or completed only when the records establish that status.

When explaining an architecture, follow one concrete input across the relevant boundaries. Show how a constraint drives a design choice, which downstream behavior changes and what readers could observe if the explanation were wrong. For an AI tool, distinguish a model's suggestion, the host's permission check, the tool call and its verified effect.

Preserve the author's documented observations, mistakes and reasons for changing their mind. When condensing a passage, keep the attribution for a decisive observation or objection. Check who first made the claim, who flagged the problem and who revised the explanation. If the material is a synthesis, present it as such. Never invent firsthand experience.

**Example.** Fewer jobs start after a dispatch limit changes. Did the dispatcher throttle starts, or did fewer jobs arrive? Compare arrivals, queue depth, and starts over matching intervals. If the queue grew while arrivals held steady, lower demand alone cannot explain the drop. Check whether the dispatcher actually enforced the limit.
