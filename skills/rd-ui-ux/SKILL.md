---
name: rd-ui-ux
description: >-
  Design user-facing interactions and interfaces for software. Use when a
  user journey, information architecture, screen layout, component states,
  responsive behavior, visual design, design system, accessibility design,
  or UI/UX handoff is the requested deliverable. Route implementation, software
  testing and independent document or code review to their owning Skills.
---

# rd-ui-ux

Turn an agreed user need into an interface design that a reviewer can walk
through and a developer can implement. For a focused interaction, use the
same workflow at the component level.

For role-based enterprise workflows, data-dense screens, shared component
decisions, or comparison prototypes, use
[Enterprise interactions and design handoff](references/enterprise-interactions.md).

## Execution Steps

### 1. Ground the design

- Identify the user, their task and success condition, entry and exit points,
  and the contexts that affect the experience, such as screen size, input
  method, role, connectivity, language, or assistive technology.
- Read the relevant PRD, existing screens, shared components, design tokens,
  and accessibility targets. Record the source and status of constraints.
  Use requirement IDs when the project has them.
- Identify decisions that would change the journey or permission model.
  Carry reversible assumptions in a draft and keep unresolved policy or
  product decisions visible to their owner.

**Completion criterion:** the design identifies who needs to accomplish what,
the in-scope journey, the design system or other baseline, and any assumption
that could change the outcome.

### 2. Design screens, interactions, and visual hierarchy

- Describe navigation, screen regions in reading order, primary and secondary
  actions, and the information needed at each decision. Use an annotated
  wireframe or screen specification for material layout decisions. Show where
  content moves, wraps, collapses, or scrolls on narrower screens.
- Specify hierarchy and density with the project's typography, spacing, color,
  and components. Use semantic tokens for roles such as text, surfaces, focus,
  errors, and success. Explain a screen-specific exception to the shared
  system and record additions separately from existing components.
- For each flow, give the state, trigger, visible feedback, available actions,
  and next or recovery state. Cover relevant initial, loading, empty, partial,
  validation, denied, success, failure, and retry paths. Say what happens to
  user input and focus when an operation fails or returns to an earlier step.
- Specify accessible names, keyboard order, focus movement and restoration,
  status announcements, and how critical meaning survives without color or
  motion where relevant. State the applicable platform or standard target
  before prescribing numeric values. Tie each check to the relevant screen or
  interaction.

**Completion criterion:** the design describes the layout and interaction
states well enough for another person to implement or walk through the user
task, including relevant small-screen, keyboard, and recovery behavior.

### 3. Review the journey and hand off

- Walk through the primary path and the highest-impact exception using the
  design at the requested fidelity. Compare the result with the requirement
  and check screen transitions, visible messages, and action availability.
- Deliver the relevant flow, annotated screen or component, state rules,
  copy, assets or token references, and observable acceptance checks. Link the
  relevant upstream requirement and record service behavior the UI depends
  on, such as authorization, validation, persistence, or an unknown request
  outcome. Let `rd-design` own detailed technical contracts.
- Record draft or decision status, open tradeoffs, and what was actually
  inspected. A mockup or walkthrough supplies design evidence. A runnable UI
  and representative user testing supply separate evidence.

**Completion criterion:** the handoff connects the user goal and visual
decisions to interaction states, technical dependencies, and checkable
outcomes. Unresolved decisions and untested behavior are visible.

## Scope and Tools

- Use the project's existing design files and tools if available. Text,
  annotated wireframes, or design files can carry the specification. Choose
  fidelity to resolve the requested decision. Compare visual or flow
  alternatives when a choice would materially affect user success.
- A requested exploratory prototype can test a named design question. Keep
  prototype output isolated from production code, label simulated behavior,
  and report what the prototype can demonstrate.
- Use `rd-requirement` for product scope or business-rule changes, `rd-design`
  for the software design, `rd-implement` for authorized code changes, and
  `rd-test` to test the running feature. Use `rd-doc-review` for
  independent review of the design document.
