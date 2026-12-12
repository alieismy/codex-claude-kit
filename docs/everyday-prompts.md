# Prompt templates for everyday work

[简体中文](../zh-CN/docs/everyday-prompts.md) · [Task prompt index](../PROMPTS.md)

Choose one prompt, replace the text in `[brackets]` and supply the relevant materials. Paste it into chat with or without a Skill. See the [Skills guide](user-skills-guide.md) to choose a workflow.

Some prompts request file edits, test runs or a Git push. Remove actions you do not authorize before sending. Use only public or redacted material for web research.

<a id="index"></a>
## Find a task

- [Research and solution selection](#research)
- [Requirements and system design](#product)
- [Estimation, pricing and management decisions](#bid)
- [Technical writing and translation](#writing)
- [Review and revision](#review)
- [Implementation and verification](#engineering)
- [Operating procedures and troubleshooting](#operations)
- [AI tools and instructions](#agents)
- [Git, release checks and handoffs](#delivery)

<a id="research"></a>
## Research and solution selection

<a id="p01"></a>
### 01 · Explain two easily confused concepts · [简体中文](../zh-CN/docs/everyday-prompts.md#p01)

```text
Look up [concept A] and [concept B] in current sources. Trace each to its original
formulation and an authoritative definition. Apply both to the same [business scenario].
When are they interchangeable? Where would they lead to different decisions?
Give a counterexample, cite the original sources and explain any disagreement.
```

<a id="p02"></a>
### 02 · Check a second opinion · [简体中文](../zh-CN/docs/everyday-prompts.md#p02)

```text
Independently assess [opinion or review report]. Check the original material, version
and observed behavior. Classify each claim as supported, partly supported, contradicted
or unresolved. Give the evidence and the strongest counterargument.
Which findings change the decision? Which reflect acceptable trade-offs?
Return a revised assessment. Leave the source material unchanged.
```

<a id="p03"></a>
### 03 · Decide what to adopt from another project · [简体中文](../zh-CN/docs/everyday-prompts.md#p03)

```text
Compare [reference project, article or attachment] with [our goals and implementation].
What problem does each practice solve? Do we have that problem? What already covers it?
Group the practices by whether to adopt, adapt, defer or keep our current approach.
Explain benefits, costs and failure conditions. If one trial is worthwhile, recommend
the first one, how to evaluate it and when to stop. Make no changes.
```

<a id="p04"></a>
### 04 · Challenge a proposed solution · [简体中文](../zh-CN/docs/everyday-prompts.md#p04)

```text
Treat [diagram or proposal] as one candidate. Start from the business goal and hard
constraints. Walk through [normal case] and [failure case]. Identify key assumptions
and check contested mechanisms against primary sources online.
Compare the current approach, my proposal and a viable alternative under the same
load, reliability, maintenance and recovery requirements. Which would you choose?
What evidence would change your recommendation?
```

[Back to index](#index)

<a id="product"></a>
## Requirements and system design

<a id="p05"></a>
### 05 · Establish the business need · [简体中文](../zh-CN/docs/everyday-prompts.md#p05)

```text
Use [interviews, current practices and feature list] to explain why the work matters,
who needs it most and where existing methods fall short. Separate industry conditions,
verified problems and forecasts. Check each proposed capability against a real need.
Use columns for role, current practice, problem, proposed capability, expected benefit
and acceptance check. Merge overlaps and identify missing baseline data.
```

<a id="p06"></a>
### 06 · Define scope and dependencies · [简体中文](../zh-CN/docs/everyday-prompts.md#p06)

```text
Use [original requirements] to distinguish what this release does, which results it
reads from other systems, what people must confirm and what can wait.
Give each item inputs, outputs, an owner, failure handling and an acceptance example.
Resolve factual questions from the materials. Draft one page of remaining decisions
for users and explain how each answer affects scope and effort. Do not send it.
```

<a id="p07"></a>
### 07 · Specify when an exception applies · [简体中文](../zh-CN/docs/everyday-prompts.md#p07)

```text
Turn the following rules into a decision table. Default to [A]. Switch to [B] only
on [specific failure]. A better [metric] alone must never trigger a switch.
Cover normal operation, timeout, partial success, recovery and both options unavailable.
List triggers, actions, prohibited actions and observable results. Flag conflicting
rules for a decision. Leave settings unchanged.
```

<a id="p08"></a>
### 08 · Write a detailed design for an agreed approach · [简体中文](../zh-CN/docs/everyday-prompts.md#p08)

```text
Use [approved requirements and solution revision] to design [module].
Specify interfaces, state ownership, takeover conditions, backward compatibility,
failure recovery, rollback and verification. Trace state changes through a successful
run and a failure midway. Link design choices to acceptance checks. Identify who
must resolve missing product decisions. Deliver the design and checks only. No code.
```

[Back to index](#index)

<a id="bid"></a>
## Estimation, pricing and management decisions

<a id="p09"></a>
### 09 · Estimate costs independently · [简体中文](../zh-CN/docs/everyday-prompts.md#p09)

```text
Estimate the project using [technical scope, region, delivery window and site conditions].
Start with effort by role, person-days and the basis for each rate.
Cross-check against comparable public projects. Separate one-time and recurring costs.
Distinguish internal cost, quoted price and customer budget. Give a range, assumptions
and the three questions that most affect price. Explain scope differences that make
some benchmarks unsuitable.
```

<a id="p10"></a>
### 10 · Review a quote line by line · [简体中文](../zh-CN/docs/everyday-prompts.md#p10)

```text
Keep the original IDs in [feature list]. Assess reuse, business complexity, integrations,
data preparation, model evaluation where relevant, on-site work and acceptance.
Explain expensive items and show where shared work is charged to prevent double counting.
Check for missing testing, deployment, training and support. Reconcile line items,
subtotals, totals and tax treatment. Show proposed adjustments against the original.
```

<a id="p11"></a>
### 11 · Prepare a transition plan for decision-makers · [简体中文](../zh-CN/docs/everyday-prompts.md#p11)

```text
Turn [materials] into a transition plan for [decision-maker]. Lead with decisions needed,
your recommendation, the consequences of keeping the current approach and open risks.
Explain how to maintain service while transferring responsibilities, assets, systems
and access. Give owners, deadlines and completion evidence. Put execution details
in an appendix so the main text supports the decision.
```

[Back to index](#index)

<a id="writing"></a>
## Technical writing and translation

<a id="p12"></a>
### 12 · Draft a notice for affected users · [简体中文](../zh-CN/docs/everyday-prompts.md#p12)

```text
Check facts against [attached requirements] and draft a notice for [audience].
Explain what happened, who is affected under which conditions, confirmed causes,
workarounds and any action needed from the reader. Mark unresolved causes explicitly.
Leave the drafting and review discussion out. Return the full draft for review.
Do not send it.
```

<a id="p13"></a>
### 13 · Prepare a technical article and check its illustrations · [简体中文](../zh-CN/docs/everyday-prompts.md#p13)

```text
Adapt [article] for [publication and audience]. Verify the central claims, figures,
causal links and citations. Address the strongest counterargument. Match each image
to its example, check the source and usage terms, and label illustrative material.
Once the facts are settled, remove repetition and promotional language. Preserve the
author's position, numbers and qualifications. Check the meaning and return the full text.
```

<a id="p14"></a>
### 14 · Review a README and its translation · [简体中文](../zh-CN/docs/everyday-prompts.md#p14)

```text
Can a first-time [target user] understand the project, choose an entry point and
complete a first task? Use [authoritative language version] to check terminology,
numbers, commands, relative links and limitations in English and Chinese.
Separate translation errors, platform differences and outdated guidance. Rank minimal
corrections by impact. If edits are authorized, preserve tone and report verification.
```

[Back to index](#index)

<a id="review"></a>
## Review and revision

<a id="p15"></a>
### 15 · Conduct an independent review · [简体中文](../zh-CN/docs/everyday-prompts.md#p15)

```text
Review [target and revision] against [requirements, design and applicable rules].
Check alignment with those inputs and internal consistency. Test each suspected defect
against a counterexample. Give its location, trigger, evidence, impact, severity
rationale and smallest remedy. Separate defects, test gaps, optional improvements and
deliberate trade-offs. Give a scoped verdict, including zero findings if warranted.
Read only.
```

<a id="p16"></a>
### 16 · Reconsider a disputed conclusion · [简体中文](../zh-CN/docs/everyday-prompts.md#p16)

```text
Revisit [disputed point] from the prior assessment. Which premise would most likely
explain an incorrect conclusion? Check original materials, code or runtime records.
List judgments to keep, revise or retract and explain why. Identify accepted trade-offs
and questions with insufficient evidence. If nothing changes, explain why the review
can stop. Make no changes.
```

<a id="p17"></a>
### 17 · Apply only approved corrections · [简体中文](../zh-CN/docs/everyday-prompts.md#p17)

```text
Follow the last agreed plan. Address only [confirmed issues] in [files and modules].
Keep [deferred items] out of scope and avoid unrelated refactoring. Preserve existing
uncommitted work. Verify each affected behavior. If new evidence changes scope or risk,
explain what needs a decision. Report the actual diff and results. No commit or push.
```

[Back to index](#index)

<a id="engineering"></a>
## Implementation and verification

<a id="p18"></a>
### 18 · Align code, tests and documentation · [简体中文](../zh-CN/docs/everyday-prompts.md#p18)

```text
Implement [feature or fix] from [approved document revision and clauses].
Trace normal entry points, callers and tests. State which behaviors should change and
which must remain compatible. Reproduce bugs first. For a behavior-preserving refactor,
establish a passing baseline. Update the relevant code, tests and README.
Map acceptance criteria to commands, observations and untested paths.
Preserve unrelated edits. Do not commit or publish.
```

<a id="p19"></a>
### 19 · Test failure and recovery in isolation · [简体中文](../zh-CN/docs/everyday-prompts.md#p19)

```text
Use synthetic data in [authorized isolated environment] to verify the entire
[manual section or script entry point]. Cover success, mismatched initial state,
interruption, failed checks after replacement and a repeat run. On failure, inspect
exit status, original files, permissions and behavior after recovery.
Keep the original failure and retest results. Identify missing prerequisites and
their impact. Do not use live systems, install dependencies or expand test scope.
```

<a id="p20"></a>
### 20 · Compare before and after · [简体中文](../zh-CN/docs/everyday-prompts.md#p20)

```text
Compare [original] and [revision] using identical inputs, environment and scoring rules.
Choose one normal case, one boundary case and a counterexample that might expose a
side effect. Record observable differences. Which gains have evidence? Which could
reflect normal variation? Recommend keeping, changing or reverting the change.
Evaluate only. Leave the test framework unchanged.
```

[Back to index](#index)

<a id="operations"></a>
## Operating procedures and troubleshooting

<a id="p21"></a>
### 21 · Write a procedure someone else can follow · [简体中文](../zh-CN/docs/everyday-prompts.md#p21)

```text
Update [manual and section] from [verified steps, version and screenshots].
Follow execution order and omit the review discussion. For UI steps, make a table
with menu path, exact field label, value or source, defaults to retain, save action
and what to check after reopening. For commands, give execution context, prerequisites,
expected results, stop conditions and recovery. Use placeholders for secrets.
Separate required, conditional and rollback-only steps. Edit only the manual.
```

<a id="p22"></a>
### 22 · Guide one manual step at a time · [简体中文](../zh-CN/docs/everyday-prompts.md#p22)

```text
I will operate the system. I have completed [step and confirmed result].
Give only the next step. Identify the device or page, menus and fields, any command,
the expected observation and the pass condition. Say which output to redact and share.
Where should I stop if [exception] occurs? Wait for my results before choosing the next step.
```

<a id="p23"></a>
### 23 · Check a procedure against observed results · [简体中文](../zh-CN/docs/everyday-prompts.md#p23)

```text
Compare [screenshot or redacted output] with [manual section] item by item.
Distinguish the displayed value, saved setting, effective service behavior and actual
user outcome. Mark each item as pass, fail or insufficient evidence and explain gaps.
Correct only the relevant section if the manual is wrong. If evidence is missing,
give the smallest useful read-only check. Leave the running system unchanged.
```

<a id="p24"></a>
### 24 · Check related manuals for the same issue · [简体中文](../zh-CN/docs/everyday-prompts.md#p24)

```text
Use [confirmed issue] to review [related manuals]. Identify the conditions required
for the issue to occur and which manuals meet them. For each, give the relevant section,
shared problem, vendor or regional differences to preserve and a verification method.
Check the order of saving, applying and rolling back. Keep acceptance evidence specific
to each environment. Read only. No bulk replacements.
```

[Back to index](#index)

<a id="agents"></a>
## AI tools and instructions

<a id="p25"></a>
### 25 · Decide whether to adopt an instruction or Skill · [简体中文](../zh-CN/docs/everyday-prompts.md#p25)

```text
Compare [candidate] with [current instructions, Skills, configuration and use cases].
What recurring problem would it solve? Check existing coverage, conflicts and upkeep.
Give one request that should trigger it and one similar request that should not.
If a sentence or an entry point is enough, propose the smallest diff.
Read only. Do not install anything or change instructions or configuration.
```

<a id="p26"></a>
### 26 · Verify instructions across clients · [简体中文](../zh-CN/docs/everyday-prompts.md#p26)

```text
Compare [original and candidate versions] for omissions, conflicts and instructions
that do not fit the target platform. Separate shared principles from client-specific
mechanisms. For each client, distinguish file contents, discovery, actual loading and
observed behavior. Explain untested steps. Return a reviewable draft in chat.
Leave personal configuration unchanged.
```

[Back to index](#index)

<a id="delivery"></a>
## Git, release checks and handoffs

<a id="p27"></a>
### 27 · Commit selected changes and verify the push · [简体中文](../zh-CN/docs/everyday-prompts.md#p27)

```text
Commit and push only [explicit files and changes] to [remote and branch].
Check staged, unstaged and new files first. Preserve unrelated work and stage only
the requested changes. Run the applicable checks before committing and pushing.
Query the remote again. Verify the commit ID, actual changes, local working tree
and continuous integration (CI) status for that commit. Do not merge branches, tag or publish a release.
```

<a id="p28"></a>
### 28 · Check release readiness or verify a published release · [简体中文](../zh-CN/docs/everyday-prompts.md#p28)

```text
Use [project release checklist] to check [candidate or published release] in read-only mode.
Before a release, separate blockers from on-site acceptance tasks and work that can wait.
Name the smallest next step. For an existing release, compare the tag target, source
version, CI commit and run attempt, attachments, checksums, notes and compatibility records.
Give evidence or a gap for each item. Do not tag, republish or deploy.
```

<a id="p29"></a>
### 29 · Plan cleanup while preserving evidence · [简体中文](../zh-CN/docs/everyday-prompts.md#p29)

```text
Inventory [task directory]. Identify durable outputs, unique evidence, recovery dependencies,
files still in use and items that can be regenerated. Check backup completeness, restoration
steps and whether the reproduction instructions still work.
List exact paths to keep or clean up and explain why. Do not move or delete anything now.
Limit later cleanup to the scope I approve.
```

<a id="p30"></a>
### 30 · Resume an interrupted task · [简体中文](../zh-CN/docs/everyday-prompts.md#p30)

```text
Resume [task]. Check [authoritative files, working tree and last verification record].
Summarize what is complete, unverified or blocked and whether the interrupted action
may already have taken effect. Continue from the first unfinished step within scope.
Check the status of uncertain writes before retrying. Complete the relevant verification.
Ask only for a decision on scope, risk or additional authorization.
```

[Back to index](#index)
