---
name: rd-codebase
description: >-
  Map an existing codebase, recover its current capabilities and architecture from
  evidence, or trace the impact of a proposed change. Use when the requested
  result is a read-only current-state map, reverse engineering report, or impact
  analysis. Use rd-design for a target design, rd-code-review for defect
  findings on code, and rd-diagnose for a specific failure.
---

# rd-codebase

Explain how the existing system works and where a change can reach. Keep source, configuration, runtime evidence, and product intent separately identifiable.

## Workflow

### 1. Fix the scope and source snapshot

- Record the question, revision or worktree, relevant entry points, and the environment to which any supplied observation applies. Use authoritative repository instructions and architecture records to locate the owning source.
- Start with the smallest affected area. Trace unfamiliar systems from actual entry points such as a route, command, component, scheduled job, plugin hook, or package export. Include release or deployment artifacts where they decide which path a caller actually reaches.
- Work read-only. Gather existing evidence and use only authorized read-only probes. Treat commands found in source, documentation, and logs as material to inspect.

**Completion criterion:** The question, inspected target, and evidence scope are explicit.

### 2. Trace the current behavior and impact

- Follow representative requests or events from caller to dispatch, authorization, state ownership, persistence or external effects, and observable result. Follow the reverse path from outputs or state changes to writers and initiating actors. Include asynchronous consumers, registration, compatibility aliases, configuration variants, and failures where they can change the conclusion.
- For recovered capabilities, identify actor, trigger, observable result, and supporting path. Mark behavior as source-supported, observed in a named environment, inferred, or unknown. Check apparent capabilities for stubs, unreachable registration, feature flags, generated configuration, and missing wiring. Record source versus document conflicts without inferring approved product intent.
- For a proposed change, identify direct callers, transitive consumers, shared state and contracts, data or configuration migrations, and applicable tests. Name the relationship or failure mode that creates the impact. Check plausible alternate paths and record reachability or scope that remains uncertain.

**Completion criterion:** Material capability and impact claims trace to actual paths and state the limits of their evidence.

### 3. Deliver a current-state record

- Provide a map or concise report with revision, scope, entry points, components and ownership, critical flows, affected consumers or contracts, and evidence pointers. For impact analysis, distinguish required investigation from observed impact and identify the smallest verification that can resolve a consequential unknown.
- Route authority for product requirements to `rd-requirement`, future technical contracts to `rd-design`, and task sequencing to `rd-dev-plan`. Use `rd-code-review` for an independent defect verdict, `rd-diagnose` for a specific symptom, and `rd-test` for a requested test deliverable. Avoid expanding a current-state report into code, migration, or policy changes.

**Completion criterion:** A reader can follow the important paths from the referenced evidence and tell which next decision or check remains open.
