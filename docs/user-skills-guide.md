# User-level Skills by role and scenario · Codex and Claude Code

[简体中文](../zh-CN/docs/user-skills-guide.md) · [First use](#start) · [Find your role](#roles) · [Write a prompt](#choose) · [Worked scenarios](#routes) · [RD examples](#rd) · [Diagrams and writing](#visual) · [Engineering tools](#engineering) · [Web research](#web) · [Skill management](#manage) · [Troubleshooting](#trouble)

**Start with the result you need today.** To review a product requirements document (PRD), open the document and use `$rd-doc-review`. To check whether a patch satisfies the same PRD, specify the change and use `$rd-code-review`. To see what the product actually does, identify a build and ask `$rd-test` to run the cases. You can start at any of these points.

This guide covers a personal selection of **35 Skills** checked on 2026-12-12. The [kit](../README.md) supplies **16 RD workflows**. The other **19 specialist and support tools** are maintained separately and installed as needed. The examples describe this selection's settings and working conventions. A plugin or an upstream copy can behave differently. All scenarios, paths, cases and sample outcomes below are illustrative.

[Jump to your role](#roles), pick the decision you face and copy one block. Each **中文** link opens the same example in Chinese. The prompts go in the client's chat box. Only blocks marked PowerShell are shell commands.

<a id="start"></a>
## 1. Try a read-only task first

A user-level Skill can be available across projects. Its `SKILL.md` describes when and how to do a job. Supporting checklists, scripts and assets may load as needed. Availability alone grants no permission to write, upload data, install software or use an account. See the [Agent Skills format](https://agentskills.io/specification) and [OpenAI's guide to building Skills](https://learn.chatgpt.com/docs/build-skills).

| Where you work | How to find the source | Start a message with |
|---|---|---|
| Codex CLI or IDE extension | Run `/skills` or type `$`. User Skills live in `$HOME/.agents/skills/`. Project copies can appear from the working directory up to the repository root. | `$rd-test` |
| Claude Code, local | Look in `/skills` for a personal `~/.claude/skills/` or project `.claude/skills/` entry. Put the slash command first. | `/rd-test` |
| Claude Code, synced from claude.ai | Check `/skills` for the account source. Use the full name when a local command shares the short name. Manage synced copies at the account source. | `/anthropic-skills:rd-test`; as an account plugin, `/rd-test:rd-test` |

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

For routine work, describe the desired result in natural language. A client may choose a Skill by its description. Name it explicitly to disambiguate similar tasks or request a specific method. Codex entries with `allow_implicit_invocation: false` need an explicit mention. This selection sets that policy for `find-skills`. If the entry is missing, [check discovery](#trouble) before using the example.

<a id="choose"></a>
## 2. Choose by role and write a request that can be checked

Give the agent the **input and its authority**, the **action and boundary**, the **deliverable**, and the **observation that would settle the question**. Replace example files with your paths, attach the relevant text or specify a revision. Say whether edits or execution are in scope.

```text
$rd-code-review Compare the current working tree with HEAD, including new files under src/review.
Use AC-2 in docs/batch-prd.md as the accepted rule. Trace the retry button through to the write.
Report only supported findings with file and line, trigger, effect and a regression case.
Read only. Flag missing runtime evidence. Do not fix or commit anything.
```

Before sending, check that the inputs are available and remove any action you have not authorized. For an advisory answer add “Return a draft in chat. Do not edit files or call external services.” For a run, identify the permitted target and data. Keep credentials and personal records out of prompts.

<a id="roles"></a>
### Find your role

Follow the links in the row that fits today's assignment. Each leads to an example and a way to check the answer. Start with any row, even if the work is already under way.

| Role | What you need | Choose by result |
|---|---|---|
| Product manager or business analyst | Turn a request into testable scope | Write a PRD with [rd-requirement](#rd-requirement). Check whether a pilot is viable with [rd-feasibility](#rd-feasibility). |
| System architect or designer | Choose a direction or specify its behavior | Compare architectures with [rd-solution](#rd-solution), define the contract with [rd-design](#rd-design) or draw it with [archify](#archify). |
| Interaction designer | Decide what an operator sees and can do | Specify the experience with [rd-ui-ux](#rd-ui-ux) or try alternatives with [prototype](#prototype). |
| Tech lead or software engineer | Understand or change an existing system | Trace impact with [rd-codebase](#rd-codebase), order tasks with [rd-dev-plan](#rd-dev-plan) or deliver a patch with [rd-implement](#rd-implement). |
| Reviewer or test engineer | Decide whether a change meets the requirement | Assess a document with [rd-doc-review](#rd-doc-review), a patch with [rd-code-review](#rd-code-review) or software behavior with [rd-test](#rd-test). |
| Reliability, performance or security engineer | Explain a failure, measure a change or assess an access rule | Investigate with [rd-diagnose](#rd-diagnose), compare measurements with [performance-optimization](#performance-optimization) or review controls with [security-and-hardening](#security-and-hardening). |
| Researcher, standards author or technical writer | Establish evidence, set a rule or explain a decision | Check a claim with [rd-research](#rd-research), draft clauses with [rd-specification](#rd-specification), write a brief or guide with [rd-writing](#rd-writing) or [edit a verified Chinese article](#chinese-editing). |
| Research analyst | Find public evidence or track updates | Look up a fact with [tavily-search](#tavily-search), compare sources with [tavily-research](#tavily-research) or track changes with [tavily-monitor](#tavily-monitor). |
| Analyst working with tables | Complete an existing list or find new candidates | Fill supplied rows with [tavily-entity](#tavily-entity) or discover matches with [tavily-list](#tavily-list). |
| Application or platform engineer | Integrate search, classify requests or guide a human through setup | Develop with [tavily-sdk](#tavily-sdk), design a typed decision with [typesafe-ai](#typesafe-ai) or draft a setup script with [wizard](#wizard). |
| Codex user or administrator | Explain unexpected instructions, manage visibility or find a missing capability | Inspect context with [codex-context-audit](#codex-context-audit), preview settings with [codex-skill-governance](#codex-skill-governance) or compare candidates with [find-skills](#find-skills). |
| Skill author or maintainer | Write instructions or check a package | Draft guidance with [writing-for-agents](#writing-for-agents) or inspect a distributable folder with [skill-maintenance-review](#skill-maintenance-review). |
| Delivery lead or outgoing contributor | Coordinate stages or help the next session resume | Track explicit gates with [rd-delivery](#rd-delivery) or prepare a continuation note with [codex-handoff](#codex-handoff). |

<a id="routes"></a>
### Three ways to work across roles

1. **“Can we pilot this next month?”** Give the architect the current manual process, capacity and decision date. Use [rd-feasibility](#rd-feasibility). If the only uncertainty is whether the team can recover a timed-out write, commission that check before specifying interfaces. A pilot recommendation is enough for the funding meeting.
2. **“The retry button sent two items.”** Preserve the build, the three initial states and the captured IDs. Use [rd-diagnose](#rd-diagnose) if the cause is uncertain. Once a fix is authorized, pass the failing case to [rd-implement](#rd-implement) and the resulting revision to [rd-test](#rd-test). Keep both observations. [See the sample handoff](#handoff-example).
3. **“Which tools can we use offline?”** Use [tavily-list](#tavily-list) to find candidates, or [tavily-entity](#tavily-entity) if you already have a list of vendors to identify. Give [rd-research](#rd-research) the shortlist and target environment. Ask [rd-writing](#rd-writing) for a decision brief only when the evidence is ready. An offline export claim still needs a local check before you promise it to operators.

For a clear request to change code and run developer checks, go straight to [rd-implement](#rd-implement). For a bounded comparison, stop when the decision has enough evidence. There is no requirement to run all 16 workflows.

<a id="rd"></a>
## 3. Use the 16 RD Skills on one feature

In this example an operator reviews records in batches. Two acceptance criteria (AC) govern the feature. **AC-1** accepts an initial batch of one to five records and rejects other counts before any write. **AC-2** permits retry only for confirmed failures. The screen must send only eligible IDs. A timeout leaves the outcome unknown until a status check settles it. For each prompt, supply these rules and the named inputs. When starting a new conversation, attach or reference the earlier result.

Use the following **synthetic fixture** wherever a prompt mentions the mixed batch. A retry is a new attempt to write. A lookup only reads the current outcome.

| Record | Initial observation | Permitted next action |
|---|---|---|
| A | Success confirmed | Leave it unchanged |
| B | Failure confirmed | Offer retry |
| C | Timed out, result unknown | Look up status. Retry becomes available only if failure is later confirmed. |

**One decision remains open.** What if an old client submits both B and C directly? The service must never retry C while its outcome is unknown. The product owner still has to decide whether to reject the whole request or process B alone. Test the shared constraint and leave the choice open until a policy is supplied.

The 15 specialists can work independently. For example, go directly to [software design](#rd-design) if the architecture is settled. The 16th workflow, [delivery coordination](#rd-delivery), applies when you explicitly request it. Each RD name in a heading opens the corresponding source instructions.

### Decide what to build

<a id="rd-requirement"></a>
#### [rd-requirement](../skills/rd-requirement/SKILL.md) · Turn interview notes into acceptance criteria · [中文](../zh-CN/docs/user-skills-guide.md#rd-requirement)

```text
$rd-requirement Draft a PRD in chat. An operator says “Retry everything that didn't finish.”
AC-1 permits an initial batch of 1–5 records and rejects other counts before any write.
AC-2 limits retry to confirmed failures. A succeeded, B failed and C timed out (unknown).
Give scope, priorities and acceptance examples. Which IDs should the screen send?
Leave two policy questions open. Who may retry another operator's batch? If an old client
sends B and C, should the API reject both or handle B alone? Do not send the questions.
```

A useful PRD separates the operator’s goal from the proposed button. It preserves priorities, exclusions and open decisions. In the mixed batch, only B is eligible. To test the expected time saving, measure the current process and compare it with the pilot.

<a id="rd-research"></a>
#### [rd-research](../skills/rd-research/SKILL.md) · Establish whether a client can retry on its own · [中文](../zh-CN/docs/user-skills-guide.md#rd-research)

```text
$rd-research Use the lockfile, client setup and redacted trace. Can this software development kit (SDK)
repeat a timed-out write without a second click in the pinned version? Check its matching official docs and source.
For each claim give the version, source location, contrary evidence and confidence.
Keep private material local. Make no service calls. Name the observation that would settle any gap.
```

Look for separate answers about the library default, the application override and the observed request. A retry branch in the source establishes a possibility. To prove a second send, look for distinct attempts correlated to the same business operation.

<a id="rd-feasibility"></a>
#### [rd-feasibility](../skills/rd-feasibility/SKILL.md) · Decide whether to fund a pilot · [中文](../zh-CN/docs/user-skills-guide.md#rd-feasibility)

```text
$rd-feasibility Two developers have four weeks. Using the attached workload and staffing notes, assess
whether to pilot batch review with one team. Compare manual review, a limited pilot and
full rollout on effort, service capacity, recovery and support cost. Show your estimate basis.
Return a recommendation, confidence, missing evidence and measurable go or stop conditions.
```

A useful result may be “insufficient evidence”. For instance, if recovery time is unknown, ask for a timed recovery exercise and identify who sets the acceptable limit. Separate the pilot decision from any commitment to roll out.

<a id="rd-solution"></a>
#### [rd-solution](../skills/rd-solution/SKILL.md) · Choose how to recover after a timeout · [中文](../zh-CN/docs/user-skills-guide.md#rd-solution)

```text
$rd-solution Use the approved PRD and latency budget. Compare synchronous completion with a recovery
lookup against a durable job ID with status polling. Keep manual review as the baseline.
Compare user wait, duplicate prevention, access, operations, migration and fallback.
Recommend a target architecture. Give the strongest objection and a condition that would
reverse your choice. Mark the decision as proposed. No code or deployment.
```

Both designs must explain what C's owner can do after losing the response. Look for who owns the outcome, what changes across boundaries and what a pilot would test. Send an accepted choice to [rd-design](#rd-design).

<a id="rd-specification"></a>
#### [rd-specification](../skills/rd-specification/SKILL.md) · Write a rule that multiple services can follow · [中文](../zh-CN/docs/user-skills-guide.md#rd-specification)

```text
$rd-specification Use our attached policy and glossary to draft an internal retry standard for batch writers.
Keep clause R-7. Define confirmed failure and unknown outcome, the obligated party,
the prohibited action, applicable exceptions and how to demonstrate conformity.
Flag any proposed obligation without policy support. Return a clause table and one example.
```

Try applying R-7 to C. Two reviewers should reach the same conclusion about whether another write is permitted. Label examples as informative, retain the source and draft status, and keep feature-specific behavior in the PRD if it has no broader scope.

### Design and review before changing code

<a id="rd-codebase"></a>
#### [rd-codebase](../skills/rd-codebase/SKILL.md) · Trace the existing behavior before estimating impact · [中文](../zh-CN/docs/user-skills-guide.md#rd-codebase)

```text
$rd-codebase Read the current checkout, including pending changes. Start at the batch review screen.
Trace submission, the worker and storage. Find who writes the status and who reads it,
including older clients and exports. Cite paths and symbols. Which readers assume two states?
Return a current-state map and impact list only. Distinguish configured and observed paths.
```

Look for a trace back from each consumer to the value it receives. If a feature switch is visible only in source, runtime reachability remains open. A proposed new status belongs in the impact section.

<a id="rd-ui-ux"></a>
#### [rd-ui-ux](../skills/rd-ui-ux/SKILL.md) · Make the next safe action clear · [中文](../zh-CN/docs/user-skills-guide.md#rd-ui-ux)

```text
$rd-ui-ux Design the operator's results panel using our attached component library.
A succeeded, B failed, C timed out. Only B can retry. C can be checked again.
Give a narrow and a wide layout, labels, focus order, screen-reader feedback, disabled
states and recovery if the lookup fails. Preserve user input. Hand off a state table, no code.
```

For each state, check its trigger, visible feedback, permitted action and recovery. Ask where focus moves if B succeeds and its retry control disappears. Use [prototype](#prototype) to compare layouts and [rd-test](#rd-test) to verify an implementation.

<a id="rd-design"></a>
#### [rd-design](../skills/rd-design/SKILL.md) · Specify the agreed interface and state changes · [中文](../zh-CN/docs/user-skills-guide.md#rd-design)

```text
$rd-design The approved PRD and architecture decision select a durable job ID with per-item lookup.
Draft the software design document (SDD) for AC-2. Define identity, state owner,
authorization, request and response examples, concurrency, duplicate handling and errors.
Cover a late success after timeout, stale clients, migration and rollback.
Trace each contract to a requirement and an observable check. Leave policy gaps open.
```

Walk C through unknown → late success → stale retry. The design should show which state wins, where the write is refused and what the caller sees. If the architecture is still undecided, take that choice to [rd-solution](#rd-solution).

<a id="rd-doc-review"></a>
#### [rd-doc-review](../skills/rd-doc-review/SKILL.md) · Decide if a design is ready for implementation · [中文](../zh-CN/docs/user-skills-guide.md#rd-doc-review)

```text
$rd-doc-review Independently review the attached SDD and screen specification against the approved PRD.
AC-2 allows retry only for confirmed failures. Does “Retry all” include unknown items?
Check both alignment with the PRD and internal consistency. Report findings first with
section, evidence, impact, severity rationale and correction. End with a verdict and
conditions for re-review. Do not rewrite the drafts or approve on the owner's behalf.
```

A label alone may be ambiguous. Check the control's defined behavior and state table before claiming a conflict. Read the full relevant section before reporting an omission. To assess a patch in the same review, use [rd-code-review](#rd-code-review).

### Plan, implement and verify

<a id="rd-dev-plan"></a>
#### [rd-dev-plan](../skills/rd-dev-plan/SKILL.md) · Give two engineers work they can start safely · [中文](../zh-CN/docs/user-skills-guide.md#rd-dev-plan)

```text
$rd-dev-plan Use the accepted SDD to plan AC-2. The old client must continue to work.
For each task identify the observable result, dependencies, shared files or test data,
a proposed check and the condition for completion. Mark what can proceed in parallel,
where the two paths meet and what blocks cutover. Identify the first ready task. Plan only.
```

A useful plan might agree a mixed-result fixture first, then let the UI and API teams work separately. Both paths meet when the real response drives the UI. Proposed checks stay unexecuted until a run supplies evidence.

<a id="rd-implement"></a>
#### [rd-implement](../skills/rd-implement/SKILL.md) · Fix a specific regression and verify it · [中文](../zh-CN/docs/user-skills-guide.md#rd-implement)

```text
$rd-implement Fix the local retry bug. AC-2 permits only confirmed failures. The current mixed result
has A succeeded, B failed and C unknown, but retry sends B and C. Use test-driven
development (TDD) through the normal entry point. First show a test failing for that reason,
then make the smallest fix. Cover the affected callers and run the relevant checks.
Preserve unrelated work. Report commands, results and remaining gaps. No commit or deployment.
```

Expect a failing observation and a passing result on the changed code, or a precise explanation if reproduction was impossible. For a **behavior-preserving refactor**, change the instruction to “Establish a passing baseline first. Keep outputs, errors, side effects and order unchanged.”

<a id="rd-code-review"></a>
#### [rd-code-review](../skills/rd-code-review/SKILL.md) · Check a patch against both intent and behavior · [中文](../zh-CN/docs/user-skills-guide.md#rd-code-review)

```text
$rd-code-review Review the current working tree against HEAD, including new files in the feature.
AC-2 allows retry only for confirmed failures. Trace the UI, direct API and old-client paths.
Look for downstream checks that could disprove a suspected duplicate write.
For each finding give file and line, trigger, effect, severity and a regression case.
Separate pre-existing issues and test gaps. Give a recommendation. Read only.
```

A request containing C demonstrates a selection error if the UI must send B alone. A later service guard may still prevent a second write. A review can have zero findings. Label author self-review and identify the revision covered by any test evidence.

<a id="rd-test"></a>
#### [rd-test](../skills/rd-test/SKILL.md) · Collect acceptance evidence on a named build · [中文](../zh-CN/docs/user-skills-guide.md#rd-test)

```text
$rd-test Run against the supplied isolated test build with synthetic data only. AC-1 accepts 1–5
items and rejects other counts before writes. Exercise 0, 1, 5 and 6. For T2 under AC-2,
use A succeeded, B failed and C unknown. Check that retry sends only B. Test keyboard use
separately. Capture visible states, submitted IDs and final writes. With fresh isolated data,
send B and C directly to the API. Check C is never retried. Leave B open pending policy.
Report target, steps, expected and actual results, evidence and status. No product edits.
```

Ask for a **plan** to get unexecuted cases, an **automation patch** to add runnable tests, or a **run/retest** for observations. A mock can establish what the screen sent. Keep persistence checks open if the service was unavailable.

<a id="rd-diagnose"></a>
#### [rd-diagnose](../skills/rd-diagnose/SKILL.md) · Distinguish a second click from a replay · [中文](../zh-CN/docs/user-skills-guide.md#rd-diagnose)

```text
$rd-diagnose Investigate a suspected duplicate after timeout on the supplied failing build.
Compare the redacted trace with a good run. Correlate input events, client sends,
worker attempts and committed writes by business key. Test a second click, automatic
client retry and worker replay as competing explanations. Report what would rule each out.
Give a minimal reproducer or the missing observation. Read only. No replay or repair.
```

Two worker attempts may share one committed effect. A timeout alone cannot identify the cause. Reconcile an uncertain write before attempting it again. Pass the failing case and evidence to [rd-implement](#rd-implement) only when repair is in scope.

<a id="handoff-example"></a>
### How to pass a failure from testing to development

**Follow one record through the handoff.** Suppose A succeeded, B failed and C timed out. The screen should offer a retry for B only. A document offering retry for C raises a document finding. A patch that sends B and C raises a code finding when the path is established. A test should capture the actual retry request and resulting state. A disabled button alone leaves the API behavior open.

Here is an **illustrative report excerpt for demo-17**. The component test can run without the browser needed for the keyboard case.

| Case | Expected | Observed | Status |
|---|---|---|---|
| AC-1 · T1 · 6 records | Reject before writing | Request rejected, no writes recorded | Pass |
| AC-2 · T2 · mixed batch, UI component | Send only B | Captured request contains B and C. Persistence unverified. | Fail |
| AC-2 · T3 · keyboard | Reach and activate retry | Required browser unavailable | Blocked |
| AC-1 · T4 · empty list | Reject before writing | Case drafted only | Not run |

For a repair and retest, retain the failing evidence, identify the changed revision and record a fresh result. A subsequent pass belongs to that revision. See the [worked engineering example](rd-engineering.md) for scope and naming decisions.

**Example continuation after a fix** (replace both build labels and attach the earlier report)

```text
$rd-test Recheck T2 from build demo-17 on demo-18 in the same isolated environment.
A succeeded, B failed and C timed out. The original retry sent B and C.
Only B should be sent. Preserve the demo-17 failure.
Record the item IDs sent by demo-18 and the final state separately. If the service is offline,
report what the UI check established and mark the persistence check blocked.
```

### Explain or coordinate the result

<a id="rd-writing"></a>
#### [rd-writing](../skills/rd-writing/SKILL.md) · Help operations decide what to do next · [中文](../zh-CN/docs/user-skills-guide.md#rd-writing)

```text
$rd-writing Use the attached verified test report to write a one-page decision brief for the
operations lead. State whether the evidence supports a limited pilot. Cite each result
by build and case. Include the strongest argument for proceeding, the unresolved keyboard
check and the decision still needed. Do not announce a launch. Return the draft in chat.
```

Check the numbers and their scope against the report. A decision brief can explain the effect of a failed case without asserting a cause. For a disputed factual premise, use [rd-research](#rd-research) before finalizing the argument.

For a correction as short as one sentence, give the original wording and the records that support the change. The [shared project template](../codex/project/AGENTS.md.template) directs these edits to `rd-writing`. If you installed just the Skill, name `$rd-writing` in Codex when you need it to handle the edit.

For [engineering documentation](../skills/rd-writing/references/engineering-documentation.md), supply the existing behavior or decision. For example, ask for a README entry that explains how to check a timed-out request and when to stop. If the team still needs to define the retry contract, use [rd-design](#rd-design). If you also use a Chinese technical editor, [choose by deliverable and action](#chinese-editing).

<a id="rd-delivery"></a>
#### [rd-delivery](../skills/rd-delivery/SKILL.md) · Coordinate stages with explicit gates · [中文](../zh-CN/docs/user-skills-guide.md#rd-delivery)

```text
$rd-delivery Coordinate the PRD, SDD, implementation and acceptance across sessions. Maintain only
docs/batch-delivery.md as the index. Link each artifact, owner, dependency, decision
and exit check. Trace AC-2 to its interface version, code revision, T2 and observed result.
Identify what can start and which results must be revisited if AC-2 changes.
This request authorizes updating the index only. No implementation, approval or deployment.
```

Use this workflow for explicitly requested coordination, stage gates or durable cross-session handoff. The index should separate a passing machine check from an owner's dated decision. A request for two documents alone stays with their specialists. A compact chat note belongs to [codex-handoff](#codex-handoff).

<a id="visual"></a>
## 4. Add a diagram, try a prototype or edit Chinese prose

<a id="archify"></a>
### archify · Show a design in a document · [中文](../zh-CN/docs/user-skills-guide.md#archify)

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
Report the release channel and results of validate, deliver, strict check and browser-check.
Report visual review separately.
```

Read `skill-release.json` for the installed channel. For offline work, disable update checks for the process with `ARCHIFY_UPDATE_CHECK_DISABLED=1` and avoid adapters that need downloads. For the native diagram above, `finalize` needs Chrome or Chromium to complete `browser-check`. Exporting the SVG also needs a browser. HTML may exist even if those steps failed. Check the SVG at its intended document width, follow every arrow, and compare labels with the state table. Record skipped browser or visual checks explicitly.

<a id="prototype"></a>
### prototype · Try alternatives for one interaction · [中文](../zh-CN/docs/user-skills-guide.md#prototype)

```text
$prototype Compare grouping by status, inline badges and a separate issues panel.
Use A succeeded, B failed and C unknown in every variant. Can the operator distinguish
a failure from an unknown result without relying on color? Include a variant switch.
Save only to .tmp/local/prototypes/batch/. Label it PROTOTYPE. Use existing tools
and in-memory data. Give one launch command, a comparison task and what you observed.
```

For a logic question, request a self-contained HTML page showing the current state after valid, invalid and boundary actions. Keep data in memory and production modules untouched. Feed the chosen behavior into `rd-ui-ux` or `rd-design`. A [prototype](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md) demonstrates a possibility. Production integration needs its own tests and authorization.

<a id="humanizer-zh"></a>
<a id="chinese-editing"></a>
### Choose a writing workflow and edit a verified Chinese article · [中文](../zh-CN/docs/user-skills-guide.md#chinese-editing)

The kit's [rd-writing](#rd-writing) can draft technical articles on its own. The separate [techwrite-zh](https://github.com/alieismy/techwrite-zh) can also write Chinese project documentation on its own. If you have both, name the intended Skill explicitly where they overlap. The following division of work is optional. Installing both does not establish a priority.

| Deliverable and action | Suggested entry when both are available |
|---|---|
| Draft or substantially revise a README, API guide, runbook, release note, postmortem or explanation of an adopted architecture | `$rd-writing`, even for a public manual |
| Write a research synthesis, evidence report, decision brief or English technical article | `$rd-writing` |
| Write or adapt a Chinese technical article, tutorial, evaluation or technical white paper | `$techwrite-zh`, including AI and software development pieces for Zhihu, WeChat or X |
| Check technical meaning or polish selected wording in an existing Chinese technical document | `$techwrite-zh`. Keep a review-only request read-only. Use [rd-doc-review](#rd-doc-review) for an independent verdict |
| Draft or substantially revise a professional article on policy, current affairs or another nontechnical topic | `$rd-writing`. For wording alone or the final Chinese edit, ask directly |

**Check the installed copy.** Use kit `v5.2.0` or later and TechWrite ZH `v0.2.0` or later. Kit `v5.1.0` lacks the engineering documentation mode. TechWrite ZH `v0.1.0` lacks platform adaptation, final editing and the typography guide. If you don't know which version is installed, look for `references/engineering-documentation.md` under `rd-writing` and `references/typography.md` under `techwrite-zh`. With an older copy, state the limitation and use a direct request within the available scope.

**Choose one final edit per version.** For a mixed Chinese article, follow the reader's main question. An analysis of AI regulation is a policy article. A tutorial on implementing the same rule is technical. After verifying facts, citations, argument and conclusions, use `$techwrite-zh` for the technical article and a direct request for the policy piece. If already polished, check only the meaning. A platform change alone never calls for a second edit.

The original selection included [humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md). Neither external Skill is required. Use the following request directly or with the selected editor.

```text
Polish only the attached, verified Chinese article for the specified audience.
Keep the output in Chinese. Remove repetition and generic promotion. Preserve the author's voice,
numbers, dates, versions, citations, actors, negations, qualifiers, causality and conclusions.
Leave ambiguous sentences unchanged and explain them separately. Reply here without editing files.
```

Compare the revision line by line. Changing “observed in the pilot” to “works in production” would change the evidence. Restore the original scope. Exclude English articles, requirements, feasibility studies, proposals, designs, standards, contracts, acceptance criteria, review findings, commands, code, configuration and logs.

<a id="engineering"></a>
## 5. Bring in specialist engineering tools when needed

<a id="performance-optimization"></a>
### performance-optimization · Measure the cost of a slow lookup · [中文](../zh-CN/docs/user-skills-guide.md#performance-optimization)

```text
$performance-optimization The supplied query plan points to the status lookup. In the disposable local benchmark
database only, compare the baseline with one candidate index. Use the same dataset,
concurrency, warm-up, cache conditions and repeated runs. Check identical results.
Report p95 latency, variation, write cost and a keep or discard recommendation.
Leave application sources and shared databases untouched.
```

The 95th percentile (p95) describes latency near the slow end of the sample. If the difference falls within run-to-run variation, the benefit is uncertain. Keep the input, command and raw measurements available. For an unexplained slowdown, start with [rd-diagnose](#rd-diagnose).

<a id="security-and-hardening"></a>
### security-and-hardening · Review the export permission boundary · [中文](../zh-CN/docs/user-skills-guide.md#security-and-hardening)

```text
$security-and-hardening Read only the attached export design, local patch and relevant tests. Identify the
protected data, who supplies each identifier and where the service checks access.
Use the supplied role matrix. Propose one allowed and one denied case with synthetic data.
Explain existing controls, any supported gap, the smallest corrective action and residual risk.
Do not contact a live system or change code.
```

A reviewer should be able to locate the authorization decision and tell what each test would observe. For example, the permitted user receives the intended rows and the denied user receives no records. Keep proposed tests separate from observations.

<a id="typesafe-ai"></a>
### typesafe-ai · Design a ticket-routing decision with Jev · [中文](../zh-CN/docs/user-skills-guide.md#typesafe-ai)

```text
$typesafe-ai Sketch a Jev design for routing support tickets to billing or technical support.
Read the current TypeSafe docs. Use synthetic examples only, including “change my address”
and a ticket with two requests. Show the minimum fields, typed questions, fallback for
no match or timeout, a manual review rule and a labeled evaluation set.
Return a design in chat. No live inference, ticket updates or file edits.
```

For [TypeSafe questions](https://docs.typesafe.ai/primitives), `Choice` selects a category, `Noul` estimates a yes probability and `Score` evaluates ordered levels. Pair a forced choice with a question about whether any category fits. A concentrated [distribution](https://docs.typesafe.ai/confidence) can still yield a wrong decision. See the [kit's Jev experiment](jev-pilot.md). Keep permission checks and side effects in application code. Synthetic examples demonstrate the routing design. Estimate accuracy separately on representative labeled data.

<a id="wizard"></a>
### wizard · Guide an operator through manual setup · [中文](../zh-CN/docs/user-skills-guide.md#wizard)

```text
$wizard Use .env.example and the supplied onboarding notes to plan a Bash setup wizard.
First show the human steps, verified menu paths, value sources, destinations and secret fields.
After I confirm the stages, draft tools/setup.sh and provide Git Bash launch instructions.
Check syntax and isolated file handling with fake values. Include skip and recovery behavior.
Do not run the full interactive flow, read real secrets or write to accounts.
```

For a [setup wizard](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md), let the operator enter secrets directly. Run `bash -n tools/setup.sh` on the draft and use the actual configuration reader to test spaces, quotes and `#` with fake values. After a failed write, inspect the destination and backup before retrying. Verify completion without printing secrets. Test both a fresh entry and pressing Enter to keep an existing value. If the reader is unavailable, label the script an unverified draft.

<a id="web"></a>
## 6. Choose among the six Tavily Skills

Use `rd-research` for an engineering judgment spanning external evidence and local behavior. If you already know what information you need from the web, choose a [Tavily workflow](https://github.com/tavily-ai/skills#workflow) below. Confirm the selected Skill's actual tool, authentication and quota. Use public or sanitized inputs. Keep private files, credentials and internal URLs out of queries.

The [sample Codex configuration](../codex/examples/config.example.toml) disables its Tavily server by default and lists only `tavily_search` and `tavily_extract` on the allowlist. Check the selected client's tool list before asking for Map or Crawl. The examples assume an existing, authorized connection for public searches. If a dependency is missing, report the gap. Skip installation, initialization and account changes.

<a id="tavily-search"></a>
### tavily-search · Verify one fact in the original source · [中文](../zh-CN/docs/user-skills-guide.md#tavily-search)

```text
$tavily-search Find the official installation page for the public Python package httpx.
For the latest stable release, check the minimum Python version against the published
package metadata. Return the release, constraint, URLs and date checked. Identify any
difference between the documentation and that release. No installation.
```

Use Search to locate sources and Extract to read a known URL. Where available, use Map to find a page on a site and a bounded Crawl to read a section. Check failed extractions. A search snippet may describe a different release.

<a id="tavily-research"></a>
### tavily-research · Compare evidence across several sources · [中文](../zh-CN/docs/user-skills-guide.md#tavily-research)

```text
$tavily-research Compare HTTPX, Requests and aiohttp for a Python service. Check supported Python
versions, timeout behavior, asynchronous usage and maintenance signals.
Use official documentation and release records. Cite sources per cell, record the date
and identify disagreements. Summarize the migration costs as estimates in a short report.
Use public information only. Respond in chat without writing files.
```

Look for comparable versions, a source for each consequential claim and visible unknowns. The assistant synthesizes public evidence here. Give [rd-research](#rd-research) the local constraints and lockfile if the decision depends on your deployment.

<a id="tavily-entity"></a>
### tavily-entity · Enrich the rows you already have · [中文](../zh-CN/docs/user-skills-guide.md#tavily-entity)

```text
$tavily-entity Use the three public organizations in vendors.csv. Keep the row IDs, order and original
columns. Add official domain and headquarters, a source per field and a status.
Confirm identity with two identifiers. Leave ambiguous additions blank and explain collisions.
Write a new dated CSV beside the input. Report counts and path. Do not update the customer database.
```

Check that the row count is unchanged and unresolved rows remain visible. A name plus the organization's own domain can establish identity. Expect `filled` or `unresolved`. This selection asks for confirmation above 25 rows.

<a id="tavily-list"></a>
### tavily-list · Find new candidates within a limit · [中文](../zh-CN/docs/user-skills-guide.md#tavily-list)

```text
$tavily-list Find up to ten open-source diagram tools with offline SVG export. Include project name,
canonical repository, license and a link supporting offline export. Exclude hosted-only tools.
Merge duplicate names by repository. Return the table in chat and save a new copy under lists/.
State which sources you covered, what you merged and why you stopped. No installation.
```

An export button in a hosted demo leaves offline use unconfirmed. Expect a bounded sample with inclusion evidence. For a second pass, supply the first table and request additional unique matches only.

<a id="tavily-monitor"></a>
### tavily-monitor · Save a baseline for later comparison · [中文](../zh-CN/docs/user-skills-guide.md#tavily-monitor)

```text
$tavily-monitor Use the two public changelog URLs I supplied. Prepare a weekly check for changes to
published version numbers. Run one extraction now. Save the definition and baseline in
a new folder named monitors/SDK version changes/. Give the current versions and alert rule.
Preserve the last good snapshot on a failed fetch. Do not schedule a job or send alerts.
```

Expect `monitor.md` and `snapshot.json`. For a fixed page, compare content hashes and inspect the changed passage. For a topic, compare new URLs. The [Search API](https://docs.tavily.com/documentation/api-reference/endpoint/search#body-max-age-hours) uses `max_age_hours` for cache age. Check tool support and publication dates separately. Changing the URLs or query needs a new baseline. Automatic runs need a scheduler and registration evidence.

<a id="tavily-sdk"></a>
### tavily-sdk · Add search to an application · [中文](../zh-CN/docs/user-skills-guide.md#tavily-sdk)

```text
$tavily-sdk Use the Python SDK version in the supplied lockfile. Draft a search and extraction
function in chat. Preserve the source URL for each passage and report failed URLs.
Show fixture-based tests for an empty result, partial extraction and timeout.
Check method names against the pinned version. No installation, credentials or live requests.
```

A code sample should distinguish an empty result from a failed call. Check the source of each passage after partial failure. If using the hosted [Research API](https://docs.tavily.com/documentation/api-reference/endpoint/research), keep the `request_id` and verify completion before reporting a finished result. This is distinct from the assistant's [tavily-research](#tavily-research) workflow.

<a id="manage"></a>
## 7. Maintain the working environment and hand off tasks

<a id="codex-context-audit"></a>
### codex-context-audit · Explain a duplicate or unexpected instruction · [中文](../zh-CN/docs/user-skills-guide.md#codex-context-audit)

```text
$codex-context-audit From this project directory, investigate why two entries named rd-test appear.
Inspect relevant instruction files, configuration sources and Skill metadata only.
Identify each source by scope. Separate confirmed duplicates from suspected overlap.
Redact personal paths. Do not read session bodies, change settings or remove anything.
```

Look for evidence from the current working directory and client, with unknowns marked. Two folders alone cannot tell you which copy ran. If the goal is an approved visibility change, use [codex-skill-governance](#codex-skill-governance).

<a id="codex-skill-governance"></a>
### codex-skill-governance · Preview a change in Skill visibility · [中文](../zh-CN/docs/user-skills-guide.md#codex-skill-governance)

```text
$codex-skill-governance Give a read-only inventory of user Skills. Separate files present, enabled settings
and visibility in this session. Estimate use over the last 30 days from available metadata.
Flag missing evidence. List proposed toggles, backup and restore steps and how to verify them.
Do not read chat contents, edit configuration, disable or uninstall anything.
```

A missing usage signal may mean the measurement is incomplete. Approve specific targets before changing settings, preserve a backup, then compare the stored settings and visibility in a fresh session. Keep project and system entries outside this scope.

<a id="find-skills"></a>
### find-skills · Compare third-party options before installation · [中文](../zh-CN/docs/user-skills-guide.md#find-skills)

```text
$find-skills We already use rd-test and rd-diagnose. Check whether they cover intermittent UI failures.
If there is a concrete gap, use the public catalog to find at most three candidates.
Compare source revision, added capability, license, scripts, dependencies and permissions.
Return a shortlist or recommend keeping the current tools. No package execution or installation.
```

Select this entry explicitly if available. A [catalog listing](https://github.com/vercel-labs/skills) is a lead. Inspect the exact payload before adopting a candidate. Any later installation needs an identified source, destination, overwrite scope and recovery path.

<a id="writing-for-agents"></a>
### writing-for-agents · Make an instruction easier to follow · [中文](../zh-CN/docs/user-skills-guide.md#writing-for-agents)

```text
$writing-for-agents Propose a shorter AGENTS.md paragraph for handling batch test failures.
Retain the trigger, required evidence, stopping condition and link to the existing runbook.
Show one request that should trigger it and one that should not. Flag any broken pointer.
Return the proposed text and rationale in chat. Leave all files unchanged.
```

Check whether the agent can recognize the trigger without reading the runbook first. Keep the details in one reachable location. A reviewer should be able to tell when the task is complete.

<a id="skill-maintenance-review"></a>
### skill-maintenance-review · Inspect a Skill package before sharing · [中文](../zh-CN/docs/user-skills-guide.md#skill-maintenance-review)

```text
$skill-maintenance-review Read only the supplied Skill directory and its translation. Check name, trigger, references,
scripts, assets, runtime requirements, permissions and license. Check that links stay inside
the package. Evaluate a matching request and a near miss. Do not execute untrusted scripts.
Give findings by location, evidence, impact, severity and remedy. No publishing or commits.
```

Check whether a recipient gets all the required files and equivalent instructions in both languages. Separate static inspection, actual invocation and publication. An import receipt alone leaves runtime behavior open.

<a id="codex-handoff"></a>
### codex-handoff · Resume one task in a fresh conversation · [中文](../zh-CN/docs/user-skills-guide.md#codex-handoff)

```text
$codex-handoff Prepare a compact handoff in chat for the unresolved T2 retest. Include scope, approved
actions, decisions, authoritative paths, current revision, pending changes, observed failures,
blocked checks and anything needed for recovery. Omit transcripts, secrets and raw logs.
End with the first safe action and its completion criterion. Do not create or move a task.
```

Paste the note into the next session, reopen the referenced files and recheck the working tree. A useful first action might be to confirm which build the test server exposes. For explicit coordination across phases, point to the [rd-delivery](#rd-delivery) index.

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
