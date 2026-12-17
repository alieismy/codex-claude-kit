# Engineering Documentation

Document an existing implementation, procedure or decision from supplied records. Start with the task that brings the reader here and the first place they are likely to look. Use only the sections that serve that task.

## Explain a decision or standard

Name the decision, its status and the constraint that drove it. Trace one relevant request through the components or state changes that explain the trade-off. Identify affected callers, failure behavior and the observation that would justify revisiting the choice. Keep proposals separate from adopted decisions.

For a standard, cite the applicable edition and clause number. Keep quoted provisions intact. Put interpretation and worked examples outside the quotation. If the source leaves a right, obligation or interface behavior open, flag that point for the owner. Drafting new terms belongs to the relevant design or specification workflow.

## Help a reader use or operate the system

| Reader task | What to include when supported |
|---|---|
| Start from a README | Intended use, prerequisites, shortest working example and recognizable result. Put optional settings after that path |
| Call an API or upgrade | Version, inputs, units, defaults, response meaning, errors and compatibility impact. Distinguish request acceptance from completion and documented behavior from observed behavior |
| Follow a runbook | Put prerequisites and warnings before the affected action. Preserve ordering, alternatives and actions that must occur together. Give an observable check, stopping condition and documented recovery path |
| Troubleshoot or reconstruct an incident | Separate symptoms, time and impact from proposed causes. Explain which observation selects each branch, what restored service and what remains unknown |

If a write times out, tell the reader what remains unknown before giving the documented status check and conditions for a safe retry. Flag any missing information. Never invent a retry, recovery command, default or success signal.

**Example.** A reader searches for `QUEUED` after a slow export. If the API only confirms that the request entered the queue, say so in the status entry. Calling the export successful could prompt the reader to consume a file that is still being built.

## Check the document at the point of use

Enter at the step, table row or error a reader might find in isolation. Can they identify the applicable version, what to do and when to stop? Retain a warning here even if it appears earlier. Use descriptive headings and link text, cite borrowed figures and check that code blocks remain copyable. Preserve indentation, anchors and the mapping between table cells and headers.

Walk through a normal case and a consequential exception on paper. Report any missing evidence that blocks safe use. Claim a successful run or a reader test only when it actually took place.
