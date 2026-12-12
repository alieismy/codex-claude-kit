# From a product need to working software

Engineering scope decision · 2026-12-12 · Local implementation and evaluation. The [current map](rd-skills-assessment.md) and [migration steps](installation.md#migrate-from-rd-review) cover the whole suite.

## Where to begin

Choose the smallest workflow that produces what the user asked for. A PRD is a product requirements document. It can be the requested result or an input to design, implementation, testing or review. A request for code and developer checks can start from a precise acceptance example. A feature with several outputs needs an orchestrator only when the user explicitly asks for coordination, gates or a durable handoff.

## Why sixteen Skills

The nine-Skill release covered documents, design and coordination. The thirteen-Skill preview split document and code review and added interaction design, implementation and functional testing. Three further tasks can stand alone even when no one is authorized to change software.

| Request | Owner and stopping point | Closest alternative |
|---|---|---|
| Which consumers would a schema change affect? | `rd-codebase` maps current paths and marks unknowns. | `rd-design` specifies the future contract. |
| Can two features be built in parallel? | `rd-dev-plan` delivers an ordered task list, dependency conditions and verification points. | `rd-delivery` coordinates explicitly requested stages, gates or lasting handoffs. |
| Did a timed-out write cause a duplicate? | `rd-diagnose` distinguishes causes or identifies the missing observation. | `rd-implement` makes an authorized repair. |

### Why rd-test

Functional acceptance remains a frequent request. The same workflow also supports unit, contract and integration tests, exploratory work, UI verification and regression tests. `rd-code-test` would suggest source access is required and obscure black-box testing of a running product. `rd-test` owns a test plan, test code, independent run or retest report. Each outcome has a different evidence requirement. For instance, the case design can specify a keyboard focus change. Proving it takes an observation on the target UI. A plan-only case is **Not run**. An inaccessible environment can leave a requested verification **Blocked**.

Keep a feature's own developer checks with `rd-implement`. Use `rd-code-review` for an independent judgment on the code, including its tests. Use `rd-doc-review` for documents, including development plans. Keep PRDs with `rd-requirement`, architectural choices with `rd-solution` and detailed software design with `rd-design`. The suite distributes one active name per responsibility.

A single general engineering Skill would reduce the discovery list, but would need to distinguish read-only work, planning, code changes and verification within the same description. Separate outcomes justify these entries. Confidence in their fit for this role is high. Confidence in reliable selection across projects is moderate. The extra descriptions and bilingual maintenance cost are real. Compare ambiguous prompts against the previous route before adding new entries.

## Worked example

Synthetic design exercise. An operator wants to review up to five records at once. An earlier design would resubmit every item after a timeout. The example shows how one acceptance decision affects different artifacts. Use only the rows the task needs.

| Owner | Evidence or decision for the next person |
|---|---|
| `rd-codebase` | Map the existing button, retry handler, worker and persistence path. Locate consumers of the old status field and distinguish enabled paths from source-only possibilities. |
| `rd-requirement` | R1 covers batches of one through five. AC-1 rejects six before changing state. AC-2 allows retry only for explicitly failed items. Record reduction in handling time as a hypothesis. Collect the current time per item before setting an improvement target. |
| `rd-ui-ux` | In the results area show success, confirmed failure and unknown outcome separately. Preserve failed inputs, focus the result summary and enable retry only on failed rows. Use a readable card layout on narrow screens. |
| `rd-solution` / `rd-design` | If the architecture remains open, compare synchronous completion and a status query with the same latency and recovery needs. Once the query is chosen, specify who owns item state, how the caller correlates a result, what lookup returns, and which old clients are affected. |
| `rd-doc-review` | A screen specification offering “Retry all” on unknown results contradicts AC-2. Locate the offending control and require a correction. This is a document finding. |
| `rd-dev-plan` | Agree on item states first. Build UI and service against isolated examples, then test the same mixed batch together. Keep old readers working during cutover. |
| `rd-implement` | Deliver one usable path through the existing entry point. Exercise the limit at five and six, then handle mixed outcomes. Include callers and relevant fixtures. Record the changed revision and developer checks. |
| `rd-code-review` | Trace the actual retry selection through the event handler and service. A filter accepting every non-success item includes unknown results. Check for a later guard before claiming a duplicate effect. |
| `rd-test` | Case T2 uses three test items returning success, failure and unknown. Retry once. Observe the visible states and the exact submitted item IDs. Expect only the failed ID. A mock can verify UI selection. If service persistence is required and the service is offline, that check is blocked. |
| `rd-diagnose` | If a duplicate appears, compare the request, worker attempt and commit by item key. A timeout alone cannot locate the duplicate. Avoid replay until the outcome is known. |
| `rd-delivery` | When explicitly requested, point from AC-2 to the approved states, interface revision, patch, T2 on the named build and open decisions. A later change to AC-2 reopens affected results. |

For a project with no existing IDs, a stable section or example is sufficient. Avoid a second requirements ledger. A finding-free review is valid. Developer checks can be reused where they prove the same outcome for the same build and environment.

## Evidence and limits

The decision question was which reusable methods give a distinct outcome or close a verified handoff gap in both clients. On 2026-12-12 we checked the specified repositories at pinned default-branch commits through GitHub file reads. Search terms included `engineering skills code-review qa-only incremental implementation TDD` and `PRD UI UX Pro Max prd manager`. To repeat, open each linked file at its commit and inspect the workflow, expected result, assumptions and side effects. Stop when those are known for a representative mechanism per source. The table reports instructions and adoption judgments. We did not execute external repositories or measure their comparative effectiveness. Overlapping advice is corroboration of a pattern, not independent performance evidence.

| Source snapshot | Mechanism inspected | Decision for this kit |
|---|---|---|
| [affaan-m/ECC · `4adeee6`](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/tdd-workflow/SKILL.md) | Turn a planned behavior into a testable promise. Connect failure evidence to the fix. | Use in `rd-implement` when the signal is meaningful. Keep project thresholds and Git policy. A universal 80% target can reward lines over outcomes. |
| [mattpocock/skills · `26fa27a`](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/code-review/SKILL.md) | Pin the comparison and separate conformity to intent from engineering quality. | `rd-code-review` adds counterexamples and baseline attribution. Missing specs limit one axis. Neither a tracker nor two agents are prerequisites. |
| [DietrichGebert/ponytail · `ebd1742`](https://github.com/DietrichGebert/ponytail/blob/ebd1742556064e4e87d94a8060ab19626d48bef8/skills/ponytail/SKILL.md) | A small change can still need updates to callers, fixtures and exports. | Check the whole affected path. A short diff can hide a missing caller or recovery case. No persona or size quota. |
| [garrytan/gstack · `2a66113`](https://github.com/garrytan/gstack/blob/2a6611374cca8e2173ea3360d0fbd62e111e54d2/qa-only/sections/exploratory.md) | Separate exploratory evidence from repair. Define the target, risk, isolation and expected observation first. | `rd-test` accepts a test-only mandate. No browser dependency, automatic patch, score or PR publication. |
| [addyosmani/agent-skills · `57d90c8`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md) | Deliver a usable slice across layers and verify it before expanding. | Keep contract-first sequencing for shared interfaces and probe a critical unknown early. Avoid automatic commits per slice. |
| [open-gsd/gsd-core · `3f3ee1b`](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-verifier.md) | Work back from the promised outcome. A file or connected path can still be a stub. | Separate implementation, integration and observed behavior. This `next` snapshot informs evidence handling only. No planning directory or CLI dependency. |
| [wshobson/agents · `5f9deaa`](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/developer-essentials/skills/e2e-testing-patterns/SKILL.md) | Concentrate end-to-end tests on important user journeys with isolated data and stable observations. | Select a test layer that actually exposes the criterion. Avoid fixed browser stacks and a mandatory page-object abstraction. |
| [zjp1997720/zhijian-skills · `2ce9185`](https://github.com/zjp1997720/zhijian-skills/blob/2ce91858fc19ab4a96cfda7e21222fcc1ba2dd25/skills/light-plan-and-work/SKILL.md) | Resolve reversible choices locally and relate evidence to a bounded task. | Use the shortest informative check before the standing gates. Skip fixed plan lengths and host-specific task lists. |
| [multica-ai/andrej-karpathy-skills · `2c60614`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md) | Make assumptions visible and keep each change traceable to the request. | Use this in implementation and review. An additional always-loaded behavior Skill would duplicate the global rules. |
| [nextlevelbuilder/ui-ux-pro-max-skill · `95b29e8`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/95b29e8302d486bb41278b3e0d3602637d7e059a/.claude/skills/ui-ux-pro-max/SKILL.md) | Use a shared visual baseline and explain per-screen exceptions. Start accessibility checks early. | `rd-ui-ux` specifies states, focus, responsive hierarchy and recovery. Keep project tokens and target standards. No catalog, search script or universal dimensions. |
| [alirezarezvani/claude-skills · `40b19f3`](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/code-to-prd/skills/code-to-prd/SKILL.md) | Reconstruct existing features through routes, data, permissions and visible behavior. | Use this for existing-product PRDs. Mark inferred intent and proposed changes. Observed implementation alone cannot settle desired policy. |
| [deanpeters/Product-Manager-Skills · `222e27f`](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/prd-development/SKILL.md) | Relate user pain to evidence, acceptance and measures that must stay healthy. | Keep release checks separate from later outcome measurement. Leave missing baselines unknown. No workshop sequence or imported template. |
| [wlzh/prd-manager · `9778ed3`](https://github.com/wlzh/prd-manager/blob/9778ed300a51dfd6d67422f11437d3a40b4fc63d/SKILL.md) | Separate product intent, screen design, technical contracts and planning. | Reuse existing identifiers across owners. Preserve project conventions and avoid a compulsory document set, folder layout or repeated approval. |

The implementation uses original instructions and synthetic cases. In particular, [Product Manager Skills terms](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/LICENSE) identify CC BY-NC-SA 4.0. The Multica file declares MIT in its metadata, while the inspection did not establish a corresponding repository license file. Neither source's templates, examples or executable assets are redistributed.

## Additional evidence for the engineering workflows

The second review checked the following files at their linked revisions. The gstack and UI UX Pro Max links reflect later snapshots than the first table. These are method choices. The external tools are optional.

| Sources | Application |
|---|---|
| [ECC](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/change-impact/SKILL.md) · [GSD](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-codebase-mapper.md) | `rd-codebase` follows callers, state and downstream readers in both directions. A map can stop with unresolved reachability and a concrete check. |
| [to-tickets](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/to-tickets/SKILL.md) · [contract-first](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/contract-first/SKILL.md) · [GSD](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-plan-checker.md) | `rd-dev-plan` turns outcomes into tasks, orders shared contracts and defines integration checks. `rd-doc-review` can challenge the plan without creating tickets. |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/diagnosing-bugs/SKILL.md) · [test-audit](https://github.com/garrytan/gstack/blob/e0a65c4fbc806f1d6a4b44790c52ca7b8d7b6dac/test-audit/SKILL.md) | `rd-diagnose` separates setup failures from the target symptom. `rd-test` checks that the assertion could catch a real regression and actually ran. |
| [ADR](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/documentation-generation/skills/architecture-decision-records/SKILL.md) · [Migration](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/deprecation-and-migration/SKILL.md) | `rd-solution` records choices and reconsideration conditions. `rd-design` and `rd-dev-plan` connect old-client compatibility to rollout and recovery. |
| [Design system](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/24355cfcc5296872bd9ebda9fe523f8b92230075/src/ui-ux-pro-max/scripts/design_system.py) · [Design QA](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/design-qa/SKILL.md) | `rd-ui-ux` starts with shared design rules and records screen exceptions. `rd-test` verifies effects on a named build and viewport. |
| [Assumption mapping](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/assumption-mapping/SKILL.md) · [PRD v2](https://github.com/wlzh/prd-manager/blob/9778ed300a51dfd6d67422f11437d3a40b4fc63d/SKILL_v2.md) | `rd-requirement` separates uncertain assumptions from acceptance decisions. `rd-feasibility` can propose a bounded trial. Changes reopen only affected downstream evidence. |

## User-level methods considered

Local method names identify comparable workflows. Consumers need no personal installation. They can keep existing tools for specialized work and select one owner for each result.

| Candidate | What carries over | What stays optional |
|---|---|---|
| `grilling`, `domain-modeling`, `codebase-design` | Resolve facts before asking questions. Use project vocabulary and identify the obligations a caller must know. | Dedicated interview, glossary edits, architecture records and competing module prototypes. |
| `prototype` | Isolate a requested design experiment and state what it can show. | Permanent UI code, an actual user study and design sign-off each need their own evidence. |
| `implement`, `tdd`, `diagnosing-bugs` | Reuse existing work breakdowns. Prove a relevant failure if possible, implement a bounded change and retest through the supported entry. | Automatic diagnosis on every change, a mandatory test-first process or manual approval of every test boundary. |
| `code-review`, `code-simplification` | Pin staged, working-tree or revision scope. Check intent, error behavior and observable equivalence separately. | Mandatory parallel agents, generic style findings and unsolicited cleanup. |
| `performance-optimization`, `security-and-hardening` | Match evidence to the claim. Check real resource constraints and trust boundaries where the change warrants it. | Dedicated profiling and hardening remain specialized engagements with separate methods and scope. |

The [test-first and simplification guide](../skills/rd-implement/references/tdd-and-refactoring.md) uses different starting checks. A feature requested with TDD needs a failing example of missing behavior. A refactor starts with a passing example of behavior to preserve. The [diagnosis workflow](../skills/rd-diagnose/SKILL.md) keeps the original symptom alongside the reduced case and checks both after an authorized repair. The [testing workflow](../skills/rd-test/SKILL.md) distinguishes observable contracts from implementation-specific assertions.

Reconsider a standalone test automation workflow when maintaining a runner or environment becomes an independent product. Leave deployment and release operations outside these Skills.

## How to check the result

The [Codex guidance](https://learn.chatgpt.com/docs/build-skills) and [Claude Code guidance](https://code.claude.com/docs/en/skills) support description-based selection and explicit invocation. Both require a distinction between listing a Skill and actually using its instructions. See [local client evidence](compatibility.md#rd-engineering-smoke) for observed limits. The [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills) motivates a later controlled comparison.

For adoption in a project, use one representative feature and one near miss. Check whether the requested deliverable selects the intended Skill, each material acceptance condition has evidence or a named gap, and review-only work stays read-only. Record tool availability, revision, environment and unresolved decisions. Stop expansion if intent is silently changed, a simulated result becomes an acceptance claim or an unrequested operation occurs. Follow the migration guide to restore the prior set. An improvement claim needs a paired comparison of outputs and cost on the same task.
