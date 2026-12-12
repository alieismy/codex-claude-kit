# Using personal Skills in Codex and Claude Code

[简体中文](../zh-CN/docs/user-skills-guide.md) · [First use](#start) · [Choose a task](#choose) · [RD examples](#rd) · [Diagrams and writing](#visual) · [Engineering tools](#engineering) · [Web research](#web) · [Skill management](#manage) · [Troubleshooting](#trouble)

**Start with the result you need today.** To review a PRD, open the document and use `$rd-doc-review`. To check whether a patch satisfies the same PRD, specify the change and use `$rd-code-review`. To see what the product actually does, identify a build and ask `$rd-test` to run the cases. You can start at any of these points.

This guide covers a personal selection of **35 Skills** checked on 2026-12-12. The [kit](../README.md) supplies **16 RD Skills**. The other **19** are optional, separately maintained tools. The examples describe this selection's settings and working conventions. An upstream copy, a plugin or another user's installation may differ. All scenarios, paths, cases and sample outcomes below are illustrative.

<a id="start"></a>
## 1. Try a read-only task first

A user-level Skill can be available across projects. Its `SKILL.md` describes when and how to do a job. Supporting checklists, scripts and assets may load as needed. Availability alone grants no permission to write, upload data, install software or use an account. See the [Agent Skills format](https://agentskills.io/specification) and [OpenAI's guide to building Skills](https://learn.chatgpt.com/docs/build-skills).

| Where you work | How to find the source | Start a message with |
|---|---|---|
| Codex CLI or IDE extension | Run `/skills` or type `$`. User Skills live in `$HOME/.agents/skills/`. Project copies can appear from the working directory up to the repository root. | `$rd-test` |
| Claude Code, local | Look in `/skills` for a personal `~/.claude/skills/` or project `.claude/skills/` entry. Put the slash command first. | `/rd-test` |
| Claude Code, synced from claude.ai | Check `/skills` for the account source. Use the full name when a local command shares the short name. Manage synced copies at the account source. | `/anthropic-skills:rd-test` |

For the ChatGPT desktop app, check the Skills selector and use `@` where available. The examples below use Codex CLI notation. In Claude Code, replace the first token only after confirming the Skill is present there. A Codex installation alone gives no assurance about Claude Code, Cowork or a remote session. See [OpenAI invocation and discovery](https://learn.chatgpt.com/docs/build-skills) and [Claude Code locations and name collisions](https://code.claude.com/docs/en/skills).

**Paste one line into the matching client.** This exercise needs no codebase, account access or files.

```text
$rd-test Design cases only. The batch accepts 1–5 items. Cover 0, 1, 5 and 6. Show expected results and status. Reply here.
```

```text
/rd-test Design cases only. The batch accepts 1–5 items. Cover 0, 1, 5 and 6. Show expected results and status. Reply here.
```

```text
/anthropic-skills:rd-test Design cases only. The batch accepts 1–5 items. Cover 0, 1, 5 and 6. Show expected results and status. Reply here.
```

Expect four cases. Reject 0 and 6, accept 1 and 5. All four should say **Not run**. Check the client's selected source or invocation indicator separately. A plausible answer by itself cannot establish which instructions loaded.

For routine work, describe the desired result in natural language. A client may choose a Skill by its description. Name it explicitly to disambiguate similar tasks or request a specific method. Codex entries with `allow_implicit_invocation: false` need an explicit mention. In this selection that includes `find-skills`.

<a id="choose"></a>
## 2. Write a request that can be checked

Give the agent the **input and its authority**, the **action and boundary**, the **deliverable**, and the **observation that would settle the question**. Replace example files with your paths, attach the relevant text or specify a revision. Say whether edits or execution are in scope.

```text
$rd-code-review Compare the current working tree with HEAD, including new files under src/review.
Use AC-2 in docs/batch-prd.md as the accepted rule. Trace the retry button through to the write.
Report only supported findings with file and line, trigger, effect and a regression case.
Read only. Flag missing runtime evidence. Do not fix or commit anything.
```

| Your immediate question | Start here | What to pass on |
|---|---|---|
| Product owner or system designer — What must the user be able to do? | `rd-requirement`, then `rd-ui-ux` if the journey is open | Acceptance examples and screen states |
| Architect — Can we afford this and which architecture fits? | `rd-feasibility` for viability, `rd-solution` for a choice, `rd-design` for a buildable contract | Constraints, decision and interface behavior |
| Software engineer — Where does the change belong? | `rd-codebase` for current behavior, `rd-dev-plan` for sequencing, `rd-implement` when ready to change it | Affected callers, patch and developer checks |
| Reviewer or tester — What can we conclude? | `rd-doc-review` for text, `rd-code-review` for changes, `rd-test` for test artifacts or runs | Findings or observed results tied to a target |
| Investigator — Why did it fail? | `rd-diagnose` for competing causes, `performance-optimization` for a measurable bottleneck | Reproducer, decisive observation or missing probe |
| Author — What can we say publicly? | `rd-research` for evidence, `rd-writing` for the article, `humanizer-zh` for approved Chinese prose | Claims with sources and a final meaning check |

These are entry points. Reuse existing decisions and skip completed work. A single request to implement a well-defined change and run developer checks can start with `rd-implement`.

<a id="rd"></a>
## 3. Use the 16 RD Skills on one feature

In this example an operator reviews records in batches. **AC-1** accepts one to five records and rejects other counts before any write. **AC-2** permits retry only for confirmed failures. A timeout leaves the outcome unknown until a status check settles it. For each prompt, supply these rules and the named inputs. When starting a new conversation, attach or reference the earlier result.

### Decide what to build

| Skill and input | Prompt to adapt | Check the result |
|---|---|---|
| [rd-requirement](../skills/rd-requirement/SKILL.md) · interview notes | `$rd-requirement Turn these notes into a product requirements document (PRD). Keep AC-1 and AC-2. Identify who can settle the missing permission rule.` | Roles, exclusions, priorities and observable acceptance criteria. If only an outside owner can answer, request a targeted questionnaire. Leave it unsent. |
| [rd-research](../skills/rd-research/SKILL.md) · disputed behavior | `$rd-research Check whether our pinned SDK retries timed-out writes by default. Compare its docs, source and our configuration. Cite each claim.` | Versions, default vs effective settings, contrary evidence, unknown runtime behavior and a way to verify it. |
| [rd-feasibility](../skills/rd-feasibility/SKILL.md) · decision constraints | `$rd-feasibility Can two developers pilot this in four weeks? Compare manual review, a limited pilot and full rollout. Label estimates.` | Cost assumptions, operating constraints, risks and a measurable condition for proceeding or stopping. |
| [rd-solution](../skills/rd-solution/SKILL.md) · alternatives | `$rd-solution Compare synchronous completion with a job ID and status lookup. Use the same latency, recovery and support criteria. Record the choice as a draft decision.` | Trade-offs, strongest objection, conditions that would change the choice, migration and fallback. |
| [rd-specification](../skills/rd-specification/SKILL.md) · shared policy | `$rd-specification Draft a team standard for retry eligibility. Give each obligation an ID, a verification method and any exception.` | Scope, terms, normative force, traceability and draft status. A feature rule needs a standard only if it will govern other systems. |

### Design and review before changing code

| Skill and input | Prompt to adapt | Check the result |
|---|---|---|
| [rd-codebase](../skills/rd-codebase/SKILL.md) · existing repository | `$rd-codebase Trace today's batch action from screen to storage. List consumers of the status field and cite the files. Read only.` | Current revision, enabled paths, affected readers and limits of static inspection. |
| [rd-ui-ux](../skills/rd-ui-ux/SKILL.md) · user task and screens | `$rd-ui-ux Design the results panel for succeeded, failed and unknown rows. Show keyboard focus, retry eligibility, narrow screens and error recovery.` | State table, labels, interaction order and what to observe on a real screen. |
| [rd-design](../skills/rd-design/SKILL.md) · chosen solution | `$rd-design Write a software design document (SDD) for the chosen job lookup. Define state transitions, item identity, duplicate submissions and old-client behavior.` | Interfaces, data ownership, permission checks, concurrency, failure recovery and a testable example. |
| [rd-doc-review](../skills/rd-doc-review/SKILL.md) · PRD and SDD | `$rd-doc-review Review both drafts against AC-2. Can “Retry all” include unknown items? Return independent findings only.` | Section, evidence, severity, consequence, proposed correction and conditions for re-review. |

### Plan, implement and verify

| Skill and input | Prompt to adapt | Check the result |
|---|---|---|
| [rd-dev-plan](../skills/rd-dev-plan/SKILL.md) · accepted design | `$rd-dev-plan Split this change into verifiable tasks. Show when UI and API work can proceed in parallel and where they must meet. Plan only.` | Dependencies, shared fixtures, completion checks and integration order. |
| [rd-implement](../skills/rd-implement/SKILL.md) · bounded change | `$rd-implement Implement AC-2 in the current project. First reproduce the wrong retry through a public interface. Make the smallest fix and run relevant tests. No commit.` | Failing observation, changed behavior, passing checks, unresolved cases and actual diff. If a failure could not be reproduced, say so. |
| [rd-code-review](../skills/rd-code-review/SKILL.md) · identified diff | `$rd-code-review Review this patch against AC-2. Check the UI and direct API calls, including the stale-client path. Read only.` | Supported regressions tied to locations and trigger conditions. Zero findings is valid. Identify any author self-review. |
| [rd-test](../skills/rd-test/SKILL.md) · target build or test plan | `$rd-test Run AC-1 and AC-2 on the supplied local test build with synthetic records. Include the API and keyboard path. Report expected and actual results with evidence.` | Unit, contract, integration or end-user checks as appropriate. Keep blocked and unexecuted cases visible. |
| [rd-diagnose](../skills/rd-diagnose/SKILL.md) · failing run | `$rd-diagnose Explain the duplicate after timeout. Distinguish a second click from a client retry or worker replay using the supplied trace. No real writes or fixes.` | A minimal reproducer, evidence against alternatives and the next distinguishing check. Reconcile an uncertain write before retrying. |

**Follow one record through the handoff.** Suppose A succeeded, B failed and C timed out. The screen should offer a retry for B only. A document offering retry for C raises a document finding. A patch that sends B and C raises a code finding when the path is established. A test should capture the actual retry request and resulting state. A disabled button alone leaves the API behavior open.

| Illustrative case | Observation | Status |
|---|---|---|
| AC-1, 6 items | Test build rejects the request and the write log is empty | Pass |
| AC-2, mixed batch | Captured retry contains B and C | Fail |
| AC-2, keyboard | Execution requested, required browser unavailable | Blocked |
| AC-1, empty list | Case drafted only | Not run |

For a repair and retest, retain the failing evidence, identify the changed revision and record a fresh result. A subsequent pass belongs to that revision. See the [worked engineering example](rd-engineering.md) for scope and naming decisions.

### Explain or coordinate the result

- [rd-writing](../skills/rd-writing/SKILL.md) — `$rd-writing Use the test report to write a one-page decision brief for operations. Separate observations, residual risks and the rollout decision still needed.` Check every number against the report. Give the reader a decision they can make.
- [rd-delivery](../skills/rd-delivery/SKILL.md) — `$rd-delivery Coordinate the PRD, SDD, implementation and acceptance across sessions. Maintain one index of owners, authoritative paths, dependencies, gate evidence and open decisions. Stop before deployment.` Use only for explicitly requested coordination. The index points to the documents. It does not confer approval.

<a id="visual"></a>
## 4. Add a diagram, try a prototype or edit Chinese prose

### archify — show a design in a document

Ask for a diagram explicitly or include it in an approved document outline. Use the accepted design for a proposed system. For an as-built diagram, provide a revision and ask for code locations. Mark disagreements between design and code. See [Archify's modes and update behavior](https://github.com/tt-a1i/archify).

| What the reader needs to see | Diagram type |
|---|---|
| Components and boundaries / ordered process and branches | `architecture` / `workflow` |
| Calls between participants / states of one item | `sequence` / `lifecycle` |
| Where data travels / keys and cardinality | `dataflow` / `erd` |
| Type relationships / single-parent hierarchy | `class` / `tree` |
| Events over time / overlapping execution spans | `timeline` / `waterfall` |

```text
$archify Use the approved state table in docs/batch-design.md to draw a lifecycle diagram.
Show timeout → unknown → status lookup. Only confirmed failures may retry.
Write docs/figures/batch.html and docs/figures/batch.svg. Keep temporary inputs in .tmp/local/.
Work offline with existing tools. No downloads, installations or updates.
Report the release channel, validation, delivery, strict checks and browser observations separately.
```

Read `skill-release.json` for the installed channel. For offline work, disable update checks for the process with `ARCHIFY_UPDATE_CHECK_DISABLED=1` and avoid adapters that need downloads. For the native diagram above, `finalize` needs Chrome or Chromium to complete `browser-check`. Exporting the SVG also needs a browser. HTML may exist even if those steps failed. Check the SVG at its intended document width, follow every arrow, and compare labels with the state table. Record skipped browser or visual checks explicitly.

### prototype — answer one unsettled interaction question

`$prototype Compare three ways to group batch results on a scratch copy of the screen. Use the same synthetic rows and a variant switch. Save under .tmp/local/prototypes/batch/. Label it PROTOTYPE. Give launch steps and observations.`

For a logic question, request a self-contained HTML page showing the current state after valid, invalid and boundary actions. Keep data in memory and production modules untouched. Feed the chosen behavior into `rd-ui-ux` or `rd-design`. A [prototype](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md) demonstrates a possibility. Production integration needs its own tests and authorization.

### humanizer-zh — polish a verified Chinese article

First settle claims, references and conclusions with `rd-writing`. Supply the verified draft and intended audience. This personal workflow narrows the [upstream editing method](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) to Chinese publication prose.

```text
$humanizer-zh Polish only the attached final Chinese article for an engineering audience.
Keep the output in Chinese. Remove repetition and generic promotion. Preserve the author's voice,
numbers, dates, versions, citations, actors, negations, qualifiers, causality and conclusions.
Leave ambiguous sentences unchanged and explain them separately. Reply here without editing files.
```

Compare the revision line by line. Changing “observed in the pilot” to “works in production” would change the evidence. Restore the original scope. Exclude English articles, requirements, feasibility studies, proposals, designs, standards, contracts, acceptance criteria, review findings, commands, code, configuration and logs.

<a id="engineering"></a>
## 5. Bring in specialist engineering tools when needed

| Skill | Example request | Evidence worth keeping |
|---|---|---|
| `performance-optimization` | `$performance-optimization Measure the known slow query on the supplied local fixture. Compare one index change with the baseline under identical load. Report p95 latency and write cost.` | Same data, environment, warm-up and repeated runs. Keep variance and trade-offs. If the only clue is “it feels slow”, start with `rd-diagnose`. |
| `security-and-hardening` | `$security-and-hardening Review the export permission boundary in this patch. Trace who can supply object IDs. Propose a minimal control and negative tests. Read only.` | Trust boundary, affected path, existing safeguards, residual risk and verification. Keep the review within the named component. |
| `typesafe-ai` | `$typesafe-ai Design a Jev ticket triage prototype with synthetic tickets. Propose typed questions, an unmatched route and a labeled evaluation set. Check the official docs. Make no live Jev inference calls.` | Minimal input, ambiguous examples, manual review and service failure handling. Keep authorization and actions in application code. |
| `wizard` | `$wizard Draft tools/setup.sh for a human operator. Specify each menu, value source, destination and secret field. Test with dummy values only. Include Git Bash steps and recovery.` | Review stages first. Check syntax, dotenv round trips and skipped steps. Confirm the actual account, repository and environment before any real write. |

For [TypeSafe questions](https://docs.typesafe.ai/primitives), `Choice` selects a category, `Noul` estimates a yes probability and `Score` evaluates ordered levels. Pair a forced choice with a question about whether any category fits. A concentrated [distribution](https://docs.typesafe.ai/confidence) can still yield a wrong decision. See the [kit's Jev experiment](jev-pilot.md).

For a [setup wizard](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md), let the operator enter secrets directly. Run `bash -n tools/setup.sh` on the draft and use the actual configuration reader to test spaces, quotes and `#` with fake values. After a failed write, inspect the destination and backup before retrying. Verify completion without printing secrets.

<a id="web"></a>
## 6. Choose among the six Tavily Skills

Use `rd-research` for an engineering judgment spanning external evidence and local behavior. If you already know what information you need from the web, choose a [Tavily workflow](https://github.com/tavily-ai/skills#workflow) below. Confirm the selected Skill's actual tool, authentication and quota. Use public or sanitized inputs. Keep private files, credentials and internal URLs out of queries.

| Starting point | Example request | How to judge the output |
|---|---|---|
| One fact or page | `$tavily-search Find the current minimum runtime for this public SDK. Read its official installation page and give the version, URL and date checked.` | Use Search to locate pages, Extract for a known URL, Map to locate pages on one site and a bounded Crawl for several pages. Read the underlying text. |
| A comparison across sources | `$tavily-research Compare three public SDKs on maintenance, platform support and exit cost. Cite primary sources per claim and flag conflicting evidence.` | Inspect coverage by question, document dates and gaps. The assistant synthesizes a report. |
| Existing names or rows | `$tavily-entity Enrich these three public supplier names with official domains and headquarters. Keep row IDs and cite each field. Leave unresolved matches blank.` | Confirm identity with two identifiers. Keep the original rows. In this selection, confirm batches above 25 rows before processing. |
| New candidates | `$tavily-list Find up to ten open-source diagram tools with offline SVG export. Include project URL, license and export evidence. Deduplicate by repository.` | Check inclusion rules and duplicates. This is a bounded search sample. |
| Changes over time | `$tavily-monitor Establish a weekly baseline for the two public changelog URLs below. Track version changes only. Save the monitor and snapshot. Do not schedule it yet.` | Check `monitor.md` and `snapshot.json`. A recurring run needs a scheduler and evidence it was registered. |
| Code that calls Tavily | `$tavily-sdk Draft a Python search and extraction integration for the pinned SDK. Preserve sources, partial failures and timeout handling. Use fixtures for tests.` | Check the actual SDK interface. A hosted [Research API](https://docs.tavily.com/documentation/api-reference/endpoint/research) task may return a `request_id` before the report is ready. |

For a topic monitor, compare new URLs. For a fixed page, compare extracted text and inspect the changed passage. The [Search API](https://docs.tavily.com/documentation/api-reference/endpoint/search#body-max-age-hours) uses `max_age_hours` for cache age. Publication dates answer a different question. Verify that the selected tool exposes the parameter. If retrieval fails, preserve the last good snapshot and mark the check incomplete.

<a id="manage"></a>
## 7. Maintain the working environment and hand off tasks

| Skill | Example request | Expected boundary |
|---|---|---|
| `codex-context-audit` | `$codex-context-audit Explain why this project sees two copies of the same Skill. Inspect effective instructions and metadata, read only. Omit session contents.` | Distinguish confirmed paths and conflicts from likely overlap. |
| `codex-skill-governance` | `$codex-skill-governance Compare installed, enabled and visible user Skills. Estimate use over 30 days. Return a dry run with restore options.` | Usage estimates have gaps. Approve specific toggles separately, back up and verify visibility after changes. |
| `find-skills` | `$find-skills Compare up to three candidates for flaky UI tests with rd-test and rd-diagnose. Include sources, added value and dependencies. No installation.` | Check existing coverage first. Inspect source revision, license, scripts and permissions before adopting a [catalog result](https://github.com/vercel-labs/skills). |
| `writing-for-agents` | `$writing-for-agents Draft a shorter AGENTS.md section for this workflow. Retain the trigger and completion check. Link to details. Return a proposal only.` | Keep essential directions visible and move task-specific detail to a resolvable reference. |
| `skill-maintenance-review` | `$skill-maintenance-review Audit the proposed Skill folder and its translation before sharing. Check links, scripts, permissions and positive and negative examples. Findings only.` | Location, severity, evidence, remedy and untested areas. Keep publishing separate. |
| `codex-handoff` | `$codex-handoff Prepare a compact continuation note in chat. Include scope, approved actions, changed files, failed checks, recovery risks and the first safe next step.` | Reference the authoritative files. Omit secrets and transcripts. No new task is created. |

For a new session, paste the handoff, reopen the referenced files and recheck the working tree. For explicit ownership and gates spanning multiple stages, maintain the `rd-delivery` index instead of copying a project history into each conversation.

<a id="trouble"></a>
## 8. Diagnose a missing or unexpected Skill

**List direct personal folders on Windows.** This PowerShell command only looks for an entry file. It excludes project, built-in and plugin inventories.

```powershell
Get-ChildItem -LiteralPath (Join-Path $HOME '.agents/skills') -Directory |
    Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') -PathType Leaf } |
    Sort-Object Name |
    Select-Object -ExpandProperty Name
```

**Compare the installed RD suite with its source.** From the kit repository root, use the installed language (`en` or `zh-CN`). This read-only check covers only the 16 managed trees under `$HOME/.agents/skills` by default. For a full local Claude Code suite, append `-DestinationRoot (Join-Path $HOME '.claude/skills')`. For a project suite, supply its actual Skill root. Check account sync and client discovery separately.

```powershell
pwsh -NoProfile -File ./scripts/install-rd-skills.ps1 -Language en -CheckOnly
```

| Symptom | Next check |
|---|---|
| Folder exists, entry missing | Inspect `SKILL.md` frontmatter, enabled state, project scope and the client selector. Refresh the session after a change. Follow the [installation guide](installation.md) for the intended client. |
| Same name appears twice | Identify project, personal, plugin or synced source. Codex can show both copies. In Claude Code prefer the full synced name when needed. Preserve the working copy until the source is clear. |
| An old prompt no longer resolves | Use `rd-doc-review` for documents and `rd-code-review` for code. Use `rd-test` for software testing, including functional acceptance. See [name migration](installation.md#migrate-from-rd-review). |
| Former standalone methods are missing | Request test-driven development or behavior-preserving simplification inside `rd-implement`. Use `rd-diagnose` for bug investigation and `rd-requirement` for stakeholder questions. |
| Skill selected but a tool failed | Record the missing prerequisite, affected step and remaining scope. A generated script, test plan or monitor definition establishes only what was prepared. |
| Answer claims success without proof | Ask for the target revision, exact action, expected and observed results, supporting artifact and what remains unverified. |

For more prompts see the [Codex examples](../codex/examples/PROMPTS.md) and [Claude examples](../claude/examples/PROMPTS.md). For the difference between a file check and a client run, see [compatibility evidence](compatibility.md).
