# API contracts and retry outcomes

Use this reference when an interface crosses a trust or representation boundary, changes an existing caller contract, or performs effects that may be retried. Apply only relevant dimensions and record policy decisions that remain unresolved.

## Boundary and compatibility contract

Identify the caller, authoritative writer, owner, trust boundary, and accepted representation. Validate and normalize weakly typed or untrusted data when entering the domain, including deserialization and storage reads when persisted data may be stale, migrated, shared, or written outside the trusted component. Establish domain invariants once and rely on them within that trusted component; revalidate when a new boundary or mutable shared state invalidates the assumption.

Specify inputs, outputs, defaults, units, absence/null semantics, invariants, errors, side effects, and ordering visible to callers. Include synchronous versus asynchronous failure behavior when it is part of the programming interface. For a change, identify affected consumers and the compatibility window, version or migration path, and rollback constraints. A schema-compatible edit can still change behavior.

## Retriable effects

Define the business intent separately from a transport attempt. For effects such as creating an order or invoking an external tool, decide who creates and retains the operation identity and which actor/tenant/operation scope makes it unique. A retry of the same intent normally reuses that identity; a new attempt ID alone cannot deduplicate the intent.

Specify these contracts where duplicate effects would matter:

- **Claim and concurrency:** establish ownership atomically with the relevant state change, or explain the coordination boundary and recovery gap. Concurrent requests with the same identity must not both execute the effect. A deduplication row by itself does not make a remote effect atomic.
- **Request binding:** bind the identity to the relevant normalized request and principal. Define how semantically equivalent representations are compared and how reuse with materially different input is rejected. A payload hash alone is not authentication or authorization.
- **In flight:** define the response while the first attempt is pending, the status query or bounded waiting behavior, and what permits ownership recovery. An expired local lease does not prove that a remote operation stopped.
- **Outcomes:** distinguish confirmed success, confirmed failure, and unknown outcome. Define which failures may safely be retried, which response is retained, and how callers recover the original result. A timeout or lost response may leave a completed remote effect with no local acknowledgement.
- **Reconciliation:** identify the authoritative status source, correlation identifier, repair/compensation owner, and escalation when status cannot be established. Without a safe replay guarantee or confirmed outcome, expose uncertainty instead of silently resubmitting.
- **Retention:** cover the longest supported retry path, including client retries, queues, delayed redelivery, offline operation, and manual recovery where supported. State expiry behavior and the duplicate-effect risk after identity/result records are removed. Do not invent a universal retention duration or claim indefinite exactly-once effects.

## Verification obligations

Select observable cases that exercise the contract: concurrent duplicate requests; the same identity with changed input or a different principal; response loss after success; interruption before and after the effect; pending requests; retryable and terminal failures; identity expiry; old callers during migration; and malformed persisted or external data. Map each applicable case to the expected state, caller response, evidence source, and owner. Design documents specify these obligations; implementation and runtime tests belong to the executing workflow.

**Completion:** an implementer can tell whether an operation may run, whether it has a known result, and how a caller safely continues. Unknown policies remain explicit decision dependencies rather than assumed guarantees.

## Provenance

Adapted from the API/interface and failure-handling methods in [Addy Osmani Agent Skills](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488), especially `api-and-interface-design` and `security-and-hardening`. This adaptation retains storage-boundary validation, distinguishes unknown outcomes, and avoids a blanket exactly-once claim. The entry Skill links the included upstream MIT notice. The source pin identifies the reviewed material; it is not a runtime acceptance claim.
