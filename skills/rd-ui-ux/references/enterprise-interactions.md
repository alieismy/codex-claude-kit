# Enterprise Interactions and Design Handoff

Use only the sections that address the feature. Keep permission policy and
technical guarantees traceable to their owners.

## Work surfaces and exception paths

- Start with the operator's goal, work cadence, consequence of a mistake,
  and likely interruptions. For tables and queues, distinguish selection
  on a page from selection across results and show retained or cleared
  selections after filtering, sorting, or pagination. Keep scope, affected
  records, and irreversible consequences visible before a bulk action.
- Give precise feedback for partial success, denied items, stale data,
  conflicts, or an unknown outcome. Say what the operator can retry or
  recover and what remains selected. Never offer a retry that assumes an
  unknown service result was a failure. Link to the governing service
  contract or mark it as unresolved.
- Make responsive hierarchy and keyboard navigation testable. Identify
  which headers, filters, row data, and actions remain in view at a
  supported narrow size. Check focus through sticky controls and overlays,
  accessible names for icon actions, and status updates without unexpected
  focus jumps. Use the project's applicable platform or standard to evaluate
  any numerical thresholds and exceptions.

## Shared design system

- Start with the project's existing patterns and design files. Give shared
  semantic roles for colors, spacing, typography, and interaction states.
  For a shared component, record its purpose, variants, states, behavior
  across input modes, and small-screen rules. Record relevant localization
  constraints such as longer labels or right-to-left content.
- Document per-screen or per-component exceptions with the constraint that
  requires them. Compare a local exception with changing the shared
  component when other screens are affected. Explain access to important
  information at each density before proposing layout or visual effects.
- For handoff, pair an annotated layout with state or interaction examples
  and observable checks. A token definition, warning-free style check,
  static drawing, keyboard walkthrough, and assistive-technology test
  each provide different evidence.

## Prototypes and design decisions

- When a prototype is requested, state the question first. Compare
  alternatives at the lowest fidelity that exposes the tradeoff. Name the
  task, candidate, observable evidence, and what outcome would change the
  design. For example, compare how quickly an operator can find failed
  rows and recover without retrying successful ones.
- Keep the prototype isolated and label simulated data, permissions, and
  service responses. Report visual inspection or a scripted walkthrough
  at its actual level. User behavior is known only for the participants
  and conditions observed.
