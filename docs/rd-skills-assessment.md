# RD Skills Assessment and Evolution

Updated 2026-12-12. The opening sections define current responsibilities. Names, counts and exclusions in earlier experiments describe those revisions only.

The current platform/source arrangement follows the [2026-10-13 scope update](compatibility.md#2026-10-13-current-support-scope): Codex and Claude are maintained, Cursor is retired, and Skills have only two canonical language trees. Earlier experiments below retain their historical scope.

## Decision

The suite contains fifteen independently usable specialists and one explicit orchestrator. The former `rd-review` becomes `rd-doc-review` with its seven existing modes and a new mode for reviewing development plans, test plans and test reports. Codebase analysis, development planning and diagnosis can each end before any code change. `rd-test` covers standalone software testing, including functional acceptance. See [engineering decisions, thirteen sources and worked example](rd-engineering.md) and [migration and rollback](installation.md#migrate-from-rd-review).

## Role Coverage

| User work | Primary Skill | Supporting Skills or inputs | Boundary |
|---|---|---|---|
| Product and system requirements | `rd-requirement` | `rd-research`, `rd-doc-review` | proposed technology is not automatically a requirement |
| Project or technology viability | `rd-feasibility` | `rd-research`, `rd-doc-review` | decision analysis, not design or adoption execution |
| Open-source, AI-tool, API, and technology research | `rd-research` | `rd-feasibility`, `rd-doc-review` | evidence first; popularity and demos are not fitness proof |
| VPN, VPS, proxy, network, and system-configuration research | `rd-research` | `rd-solution`, `rd-design` | establish environment, topology, threat boundary, verification, and rollback |
| System and software architecture | `rd-solution` | `rd-research`, `rd-doc-review` | option selection and high-level architecture, not detailed contracts |
| Implementation-ready technical design | `rd-design` | `rd-research`, `rd-doc-review` | design configuration and rollback contracts, not operational commands |
| Standards and normative documents | `rd-specification` | `rd-research`, `rd-doc-review` | authority, applicability, and conformity remain explicit |
| Technical articles, white papers, evidence reports, decision briefs | `rd-writing` | `rd-research`, `rd-doc-review` | audience-ready narrative after evidence is stable |
| Technical or public-affairs fact-checking and argument review | `rd-research`, `rd-doc-review` | `rd-writing` | claim-level evidence and position-neutral review standards |
| Multi-document programs, phase gates, artifact status, and cross-session handoff | `rd-delivery` | only the specialist Skills required by the engagement | explicit orchestration only; never a mandatory pipeline |
| Interaction and visual design | `rd-ui-ux` | `rd-requirement`, `rd-design` | walkthrough-ready screens and states with explicit prototype limits |
| Codebase and change impact | `rd-codebase` | source revision and real call paths | separate facts, inferred intent and target behavior |
| Development plan | `rd-dev-plan` | requirements, design and target repository | tasks, shared resources and checks without execution |
| Failure diagnosis | `rd-diagnose` | failing build, symptoms and evidence | cause or next discriminating check, repairs scoped separately |
| Feature implementation and fixes | `rd-implement` | `rd-design`, `rd-ui-ux` | code and developer checks, direct entry for clear small changes |
| Independent code review | `rd-code-review` | requirements, contracts and the actual diff | read-only by default, separate findings from fixes |
| Software testing and retest | `rd-test` | requirements and target environment | cases, automation or authorized execution with evidence limits |
| Deployment, release, security scanning | client or project specialists | applicable design and test inputs | separate operational authority |

## Ownership criteria

- `rd-delivery` coordinates artifacts, dependencies, gates and handoffs only on explicit request. Each specialist owns its stage outputs.
- `rd-writing` owns narrative composition, `rd-research` supplies evidence and `rd-doc-review` assesses documents. Keep reviewer recommendations separate from stakeholder approvals.
- Open-source and AI-tool research, infrastructure/configuration research, and fact-checking share the same evidence contract. They are modes under `rd-research`, with focused references loaded on demand, rather than three competing top-level Skills.
- Research-report and article review are modes under `rd-doc-review` because they share findings, severity, remediation, and verdict mechanics.
- External-stakeholder questionnaires are a conditional `rd-requirement` elicitation mode, not an independently triggerable lifecycle or authoring domain.
- Designs, code, developer checks, independent review and software tests call for distinct evidence. Scope deliverables to the request and use existing project tools.

## External Design Evidence

The following records predate the engineering expansion. For coding, testing and review scope, the current map and [engineering decision](rd-engineering.md) supersede earlier exclusions.

- The 2026-09-20 [Astra guidance adoption and comparison](astra-guidance-adoption.md) records the bounded use of current OpenAI guidance and PrompTessor's task-template examples: instruction-blocker attribution and an optional task authority/completion block. The change preserves Skill bodies, descriptions, permissions, and invocation policies; its supplied-text comparisons do not establish native loading or cross-client behavior.
- The 2026-09-20 [dual-model evaluation](dual-model-compatibility.md) checks that dated shared combination with Sol and Astra at high reasoning/high verbosity, preserves failures and native blockers, and adds a concise decision-brief fixture to `rd-writing` eval 4. At that baseline, each canonical language tree had 44 output cases; that change left the nine Skill bodies and routing unchanged.
- The 2026-10-05 [forward-looking RD update](forward-looking-rd.md) adds contextual opportunity seeking and stage-appropriate recommendation strength to shared conduct, feasibility, solution, research, and the relevant review references. Three synthetic cases bring each canonical language tree to 47 output cases. The record separates the bounded supplied-text comparison from native loading, delegation, and production evidence.
- The later 2026-10-05 [seven-source follow-up and bounded pilot](upstream-learning-pilot.md) separates native `rd-review` loading from output quality and compares optional evidence-reuse and design methods with existing supplied text. Four synthetic delivery/design cases bring each canonical language tree to 51 output-case definitions. The report records adoption decisions, measured cost fields, inherited-context limits, and the remaining real-workflow evidence gap.
- A subsequent [real-artifact handoff](upstream-learning-pilot.md#real-artifact-handoff-follow-up-2026-10-05) used that actual repository package to reconstruct the reported evidence and prepare all fourteen prompts offline. It fixed an exact-manifest serialization gap without changing the original experiment or Skill instructions; long-term workflow and application-interface benefits remain unmeasured.
- The [professional-scenario adoption follow-up](rd-method-adoption.md) maps existing coverage, optional method candidates, and exclusions across all nine responsibilities. A real current adoption brief and one proxy reader completed seven reading tasks without a material explanation defect; the first draft and all Skill instructions remain unchanged. The record allows bounded capability trials without requiring a prior baseline failure and keeps human and external-business outcomes unverified.
- The subsequent [real requirement follow-up](rd-method-adoption.md#real-requirement-follow-up-2026-10-05) records one external-project requirement, two source-verified Minor repairs, and authorized local HTTP/browser checks. Both scheduled method-comparison calls timed out without complete drafts, so incremental method benefit remains unknown. Retain the worked example and optional ambiguity-focused scenarios; Skill instructions and the 51 canonical output definitions per language remain unchanged.
- The [Agent Skills specification](https://agentskills.io/specification) makes `name` and `description` the discovery layer and recommends progressive disclosure, focused references, validation, and a main file below 500 lines.
- Current [OpenAI Codex skill guidance](https://learn.chatgpt.com/docs/build-skills) says descriptions should front-load the use case because large installed Skill sets may have descriptions shortened or omitted from the initial list. It also documents optional `agents/openai.yaml` metadata for ChatGPT/Codex desktop use.
- The former [openai/skills repository](https://github.com/openai/skills) is marked deprecated for current distribution examples; [openai/plugins](https://github.com/openai/plugins) is the current packaging reference. This repository retains direct Skill folders for cross-client authoring and adapters; plugin packaging is a separate distribution decision.
- Anthropic's [Agent Skills engineering guidance](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) recommends starting from observed capability gaps, evaluating representative tasks, and splitting mutually exclusive context into on-demand resources.
- Matt Pocock's [research Skill](https://github.com/mattpocock/skills/blob/v1.2.3/skills/engineering/research/SKILL.md) reinforces primary-source research and one cited artifact. His renamed [writing-for-agents guidance](https://github.com/mattpocock/skills/blob/v1.2.3/skills/productivity/writing-for-agents/SKILL.md) treats agent instructions as an information-architecture problem: front-load trigger context, load only decision-relevant detail, define exhaustive completion checks, keep one source of truth, and prune duplicated or stale guidance. The 2026-08-07 audit pinned release `v1.2.3` to Commit [`6acc160e4e0cd062dbbbd7a1b26ae92855edf07e`](https://github.com/mattpocock/skills/commit/6acc160e4e0cd062dbbbd7a1b26ae92855edf07e); the 2026-08-31 follow-up separately pinned unreleased `main` to [`6654f6b60cd9d5be8b54c6fafe44346dabeb3b76`](https://github.com/mattpocock/skills/commit/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76) and examined its [to-questionnaire Skill](https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/productivity/to-questionnaire/SKILL.md). Only mechanisms that fit document delivery were independently adapted.
- [Trellis](https://github.com/mindfold-ai/Trellis) persists scoped specs, task artifacts, verification context, and session handoffs and uses Plan / Implement / Verify / Finish boundaries. This project adapts only the document-delivery mechanisms: authoritative artifacts, decision-complete work packages, phase gates, status discipline, and durable handoff. It does not copy the `.trellis/` directory model, task scripts, coding workflow, or mandatory approval state machine.

## Matt Pocock Skills 1.2.0–1.2.3 and 2026-08-31 Main Audit

The release audit inspected [`v1.2.0`](https://github.com/mattpocock/skills/releases/tag/v1.2.0), which introduced portable `agents/openai.yaml` metadata and explicit-only Codex policy, then verified [`v1.2.3`](https://github.com/mattpocock/skills/releases/tag/v1.2.3) at Commit `6acc160`. Release `v1.2.2` restored model invocation for `writing-for-agents`; `v1.2.3` improved secret redaction and removed Claude-specific subagent wording. No `v1.2.1` GitHub release was present at inspection time. The 2026-08-31 follow-up kept that release baseline separate from unreleased `main@6654f6b`, which was 39 commits after `v1.2.3` while `package.json` still declared `1.2.3`.

| Mechanism | Decision | Adaptation in this project |
|---|---|---|
| User-invoked orchestration vs. model-invoked reusable discipline | Adopt, revised 2026-10-01 | `rd-delivery` is used only when the request explicitly asks for orchestration; the request need not name the Skill. The earlier named-invocation flags (`policy.allow_implicit_invocation: false` and `disable-model-invocation: true`) were removed because they blocked such requests while a bounded smoke run showed the model reading the Skill file directly. The standard/Codex Skill roots retain portable `name` and `description` frontmatter. |
| Checkable, demanding completion criteria for each step | Adopt | Every numbered step in all nine canonical Skills now has one English or Chinese completion criterion, and repository validation enforces exactly one criterion inside each step across adapters. |
| Single source of truth; maps and handoffs as indexes rather than stores | Adopt | The delivery record points to authoritative artifacts and decision records instead of duplicating full content. |
| Agent documents as context and cognitive-load routers | Adopt | Project `AGENTS.md` owns stable authority, routing, and completion rules; detailed RD procedures remain solely in the nine Skills. Environment-discoverable facts are checked at use time rather than cached as durable prose. |
| Secret and sensitive-identifier redaction in diagnostics and handoff | Adopt and broaden | Research, writing, review, and delivery now redact secrets and unnecessary personal or infrastructure identifiers while preserving controlled evidence pointers and reproducibility boundaries. |
| Frontier planning under uncertainty | Adopt with document semantics | `rd-delivery` separates ready-to-define work, in-scope work that is not yet precise enough, and out-of-scope work; only precise, independently reviewable outputs become work packages. |
| Facts are retrieved; stakeholder decisions remain human-owned | Retain and strengthen | Requirements now flag evidence and route feasibility decisions instead of making premature verdicts; feasibility records decision authority; the other workflows continue to separate discoverable facts from authorized decisions. |
| Convert an external knowledge or authority gap into a questionnaire | Adopt with requirements semantics | `rd-requirement` uses an on-demand reference only when an identifiable external owner holds a blocking answer. The questions separate facts, decisions, and approval; the current user confirms the recipient and required return rather than answering on that person's behalf. |
| Parse Skill YAML and verify reference pointers in a real consumer-compatible shape | Adopt as a maintainer gate | A pinned PyYAML validator rejects malformed and duplicate-key frontmatter or `agents/openai.yaml`, missing or escaping local links, unlinked reference files, nested references, and reference-to-reference chains. PowerShell retains the repository-specific semantic checks. |
| Primary-source research in one cited artifact | Already adopted | `rd-research` uses an explicit source hierarchy, counterevidence, version/date context, one canonical evidence package, and downstream handoff. |
| Two-axis review | Already stronger in scope | `rd-review` applies alignment/evidence and intrinsic-quality/argument axes to requirements, feasibility, research, proposals, designs, standards, and articles rather than only code diffs. |
| Router Skill for many manual commands | Do not adopt now | Only `rd-delivery` requires an explicit orchestration request; the eight specialists at the time were model-invoked and independently triggerable, so a second router would add cognitive and maintenance load without a distinct deliverable. |
| Mandatory background research agents | Do not adopt | Parallel research can be useful, but the Skill must remain correct when subagents are unavailable, unsuitable, or not authorized. |
| Issue-tracker state machines, coding flows, TDD, implementation, and code review | Do not adopt | They conflict with the repository's intentional document-delivery and system-design scope. |
| Tracker-specific maps, ticket labels, assignment claims, and automatic external writes | Do not adopt | Durable repository artifacts and explicit authority are portable; external tracker mutation remains task- and authorization-specific. |
| Canonical “Call the Skill tool” wording | Do not adopt cross-platform | Claude Code documents a Skill tool, but current OpenAI guidance documents explicit `$skill` and description-based implicit selection instead. Platform-specific invocation wording must not enter the canonical shared Skills without runtime evidence. |

The project does not copy upstream coding, ticket, TDD, wizard, or mandatory-subagent workflows. It adopts portable instruction mechanics only, and keeps the repository's document-delivery and system-design scope authoritative.

## VibeCoding 9.9.6 Reference Audit

The local VibeCoding Codex 9.9.6 tree was reviewed as a design reference, not as an upstream dependency. Its most useful contribution is a set of document-governance mechanisms:

- Keep long-lived need and intent, current-state architecture, engagement-specific change design, decision rationale, evidence, and review findings in distinct authority layers.
- Distinguish reproducible machine gates from human decisions. A waiver requires authorized ownership, rationale, bounded scope, residual risk, and a re-review trigger.
- Return a failed gate to the nearest affected work package instead of restarting unrelated stages; unresolved repeated failure becomes an explicit blocker.
- Invalidate affected downstream reviews and approvals after a material upstream change.
- Validate authoritative pointers and report missing, stale, or repository-escaping paths.
- Promote a rule into durable project guidance only when it is traceable to an explicit requirement, a recurring observed failure, or a material project risk, and has a verification path.

The following mechanisms were deliberately not adopted:

| Candidate | Decision | Reason |
|---|---|---|
| PACE lifecycle and `.ai_state` state machine as a project-wide default | Do not adopt | Coding-oriented and too invasive for this repository's document-delivery scope |
| Athena/Quantum Skill families and named subagents | Do not adopt | Duplicate current specialist ownership and depend on source-specific routing assumptions |
| Full default hook bundle | Do not adopt | Excessive operational surface; native Windows portability and output contracts are not demonstrated |
| `approval_policy = "never"` with `danger-full-access` | Do not adopt | Removes both approval and sandbox boundaries; unsuitable as a public or project default |
| Hard-coded model context and compaction limits | Do not adopt | Model-specific assumptions were not justified by current official configuration evidence |
| Literal text or scripts from the reference tree | Do not adopt | No license, `COPYING`, or `NOTICE` declaration was found; only independently expressed mechanisms were adapted |

The source `config.toml` failed the schema checked during the 2026-08-31 review because `windows_wsl_setup_acknowledged` was not a recognized top-level property. The tagged Codex `0.153.4` schema and live schema rechecked on 2026-09-07 are byte-identical to the prior `0.153.2` snapshot and still omit that property, although the current configuration reference lists it as a Windows-only boolean. The reference likewise describes `agents.max_threads` as a legacy alias, while the `0.153.4` schema exposes only `agents.max_concurrent_threads_per_session`; public examples therefore use the canonical key. Treat these differences as documentation/schema mismatches and report schema acceptance separately from runtime support. An opaque `[desktop]` table may pass schema validation because it permits additional properties, but that does not prove arbitrary keys have runtime effect. These conclusions were checked against the current [Codex config reference](https://learn.chatgpt.com/docs/config-file/config-reference), [configuration schema](https://developers.openai.com/codex/config-schema.json), and [hooks documentation](https://learn.chatgpt.com/docs/hooks).

The 2026-08-31 governance review adds a value-first execution contract without creating another Skill domain: make the current stage, primary outcome, and shortest evidence path explicit; reuse applicable gates; and add generalized validation, broad matrices, or security hardening only when approved scope, an observed reproducible failure, an authoritative requirement, or a material risk justifies them. The contract belongs in maintained agent rules and the explicit `rd-delivery` orchestrator, not as duplicated always-loaded prose in every specialist Skill.

## Addy Osmani Agent Skills Selective Adoption

The 2026-09-17 source review pinned [`addyosmani/agent-skills` at `be4e44a`](https://github.com/addyosmani/agent-skills/tree/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39) and inspected its [MIT license](https://github.com/addyosmani/agent-skills/blob/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39/LICENSE). Its 25-Skill coding lifecycle is useful comparative material, not the target taxonomy for this document-delivery repository. Compatible mechanisms were independently expressed; no upstream Skill body or executable code was copied.

| Candidate and source | Decision | Local result or re-entry condition |
|---|---|---|
| [Pressure cases](https://github.com/addyosmani/agent-skills/blob/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39/evals/README.md) and resistance to rationalizing skipped checks | Adopt as evaluation material | Add normal/pressure pairs for static-evidence overclaims and prior-reviewer anchoring. Do not add anti-rationalization tables to every Skill without a demonstrated gap. |
| [Independent review discipline](https://github.com/addyosmani/agent-skills/blob/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39/skills/code-review-and-quality/SKILL.md) and [constraint discipline](https://github.com/addyosmani/agent-skills/blob/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39/skills/constraint-driven-development/SKILL.md) | Adapt to document evidence and authority | Recheck each inherited finding; test unapproved criterion relaxation alongside a valid limited-pilot approval and exception. Preserve historical failures without inventing an absolute prohibition on requirement changes. |
| [Different adoption paths for new and established projects](https://github.com/addyosmani/agent-skills/blob/be4e44a9fbc5e8df0beaefadbb28bd22ee61cc39/README.md) | Adopt with narrower scope | Start with the actual deliverable on either path; preserve established authority and approvals. Usage can be gradual even though the existing installer manages all nine Skills. |
| Whole coding lifecycle, meta-router, default hooks, mandatory reviewer/cross-model steps, and a numeric 95% confidence target | Do not adopt | No distinct document-delivery gap justifies the extra scope, loading cost or unsupported certainty. Existing specialist ownership and evidence-based completion remain authoritative. |
| Upstream routing scorer and execution harness | Do not import | The inspected routing tokenizer drops Chinese text and its description regex reads folded YAML as `>-`; the behavior harness supplies Skill text explicitly to Claude. Its scores do not establish this repository's multilingual routing or net benefit. Reopen only for a reproduced routing defect and a task-appropriate comparison. |
| Plugin packaging, capability map, rejected-change ledger | Defer | Reopen packaging for an observed distribution need; a map for repeated ownership/discovery failures; a ledger for repeatedly reconsidered consequential alternatives that existing decision records cannot cover. Do not add new competing authorities by default. |

The [bounded Codex pilot](agent-skills-pilot.md) ran six Chinese cases against existing `rd-research` and `rd-review` text, with 24/24 assertions passing under task-agent semantic grading. No attributable instruction gap was found, so Skill bodies, descriptions, routing and permissions remain unchanged. The full responses and grading evidence are durable repository artifacts. This is one observation per case, not an independent benchmark, native-discovery test, cross-client result, or causal improvement claim; there was no no-Skill control. Other reviewers' reported run counts were not rerun or adopted as this project's execution evidence.

## Implemented Quality Controls

- Each language has 16 Skills with 188 trigger cases and 109 output cases. These counts describe evaluation definitions. Dated counts below retain their historical scope.
- At least eight positive/near-miss trigger cases per Skill, with at least three cases on each side; the 2026-08-31 canonical English and Chinese roots each contain 76 cases
- At least three output-quality evals per Skill; after integrating the released v1.7.4 design eval, the 2026-09-17 canonical English and Chinese roots each contain 42 cases: 36 from v1.7.4 plus six fixture-backed adoption cases. The earlier pilot baseline contained 41 including those six.
- Focused `references/` for specialist modes such as discovery, design, testing and review
- `agents/openai.yaml` UI metadata without MCP dependencies; specialist Skills retain default invocation policy
- `rd-delivery` alone requires an explicit orchestration request in the request content; no platform-specific invocation flag restricts it to named invocation
- Global `AGENTS.md` v7.8 keeps truthfulness, response modes, value-first execution, context health, execution efficiency and context hygiene, pre-output review, output rules, evidence-state boundaries, no-change legitimacy, bounded implementation discipline, existing-behavior and instruction-surface protection, validation-failure attribution, task routing, and a compact per-domain baseline active without duplicating full Skill workflows; unavailable or unselected Skills therefore degrade explicitly instead of removing the control plane
- Codex and Claude control surfaces distinguish documentation, source, static/effective configuration, runtime, and production acceptance, and accept a supported no-change conclusion
- Two canonical English and Chinese Skill trees preserve the request-based `rd-delivery` invocation contract; installation and packaging read those sources without maintained platform Skill mirrors
- A PowerShell installer limits replacement to the declared sixteen Skills, verifies backups and staging trees, restores on replacement failure, and supports a read-only exact-tree check
- Repository validation uses real YAML, TOML, JSON, and JSON-Schema parsers, then verifies Skill structure and references, LF endings, required bilingual equality, value-first and evidence contracts, Codex example schema/runtime-baseline semantics, cross-platform reasoning governance, Context7 version consistency, platform prompt prefixes, Claude Bash/PowerShell permission and attribution settings, Unix installation prerequisites, maintainer/context/prompt contracts, current GSD attribution, and the `.tmp/local/` boundary
- The [negative regression runner](../scripts/test-validator.ps1) exercises the maintained Skill, rule, configuration, prompt, installation, and attribution contracts, including rejection of retired Cursor source roots

The JSON eval files define routing and output expectations but do not themselves execute models. The 2026-09-17 pilot supplies bounded execution evidence for six Chinese cases only. Runtime evaluation should progress from an environment and authentication smoke test to changed-surface cases and related regression; run the full Codex/Claude with-Skill and comparison matrix only for shared routing, public contracts, release decisions, observed cross-surface risk, or an explicit request. Record selection, assertions, tokens, and elapsed time at the evidence level actually reached. The next description change should therefore come from observed false triggers, missed triggers, premature step completion, broken handoffs, duplicate authority records, or low-quality real outputs. Adding another top-level Skill without an independently triggerable deliverable or workflow would be speculative.
