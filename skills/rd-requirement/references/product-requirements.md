# Product Discovery and Existing Behavior

Use the part that addresses the request. Carry existing identifiers and
decisions forward when revising a PRD.

## Product discovery and release scope

- Start with a user or role, the work they are trying to complete, the
  current workaround or alternative, and the consequence of the problem.
  Prefer observed behavior and relevant records. Attribute each finding and
  label stakeholder expectations and inferred intent separately.
- Find the few assumptions that could reverse a decision. Check value to
  users, usability, organizational or economic viability, and technical
  feasibility. Include a material fairness, privacy, or accessibility risk
  when the idea depends on it. Prioritize high consequences and weak
  evidence without manufacturing precise scores.
- For a consequential unknown, state the current evidence and a question
  with an observation that could weaken the idea as well as support it.
  Name who can decide, what resources are needed, and whether to keep,
  defer, narrow, or reject the affected scope for different results.
  Use `rd-feasibility` when a separate viability decision is required.
- For a multi-step product, map user activities in order, then choose the
  smallest coherent outcome for the first release and name the outcomes
  deferred. Include enabling constraints or dependencies where they affect
  the release. An engineering increment that checks whether components
  connect may help build the feature. The release slice should still
  describe what a user can achieve.
- Keep outcome measures, observable release acceptance, and exploratory
  results distinct. Record whether a requirement is proposed, ready for
  review, or approved by its authority.

## Reconstructing a requirement from a live or existing system

- Pin the revision or environment, entry points, user roles, and applicable
  defaults and feature flags. Inspect relevant code, tests, and any
  authorized running evidence. For broad discovery, use `rd-codebase` to
  trace entry points, rules, integration boundaries, and affected consumers.
- Record the observed flow, permissions, alternate paths, data boundaries,
  and failure behavior that matter to users. Label each item by evidence
  level. Code that *can* serve a path under a flag and a test using a fake
  are different evidence from the behavior of a named deployed build.
- Separate the current baseline, confirmed business intent, and proposed
  change. For example, an old export silently excludes closed records. The
  observation establishes current behavior in the checked environment.
  Whether exports *should* include those records is a product decision.
- Return a scoped baseline and candidate requirements with their source,
  status and verification gap. Keep contradictions visible. A stakeholder
  can confirm the governing rule while the draft proceeds with unaffected
  items.
