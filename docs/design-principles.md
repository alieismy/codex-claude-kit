# Design Principles

## Deliverable-Driven Work

The framework routes work toward concrete deliverables:

- product requirements documents and software requirements;
- feasibility studies;
- evidence packages and source notes;
- technical proposals;
- high-level designs and construction plans;
- detailed software designs and interface contracts;
- user-interface and interaction designs;
- implementation with developer verification;
- software test cases, automation, and observed results;
- standards and specification drafts;
- independent document and code review findings;
- clause-level revision recommendations.

The fifteen specialists own distinct deliverables. A PRD establishes expected behavior, a software design specifies contracts, and an interaction design defines what the user can do and observe. Existing behavior, a task plan and failure diagnosis are independent outputs and can each stop before implementation. Implementation traces the delivered change to those inputs. Software tests trace observed behavior to acceptance criteria, and independent review evaluates the document or diff. Select the workflow that fits the current request. Use `rd-delivery` only when the user explicitly requests multi-stage or multi-document coordination.

## Minimal Necessary Change

Agent work should be narrow enough that every changed line can be traced to the user's request.

Avoid:

- opportunistic refactors;
- unrelated formatting churn;
- speculative abstractions;
- dependencies that are not required by the task.

## Evidence Discipline

Claims should be backed by the strongest practical evidence:

1. target document text, quoted clauses, or approved upstream requirements;
2. official documentation, standards, laws, regulations, or RFCs;
3. system facts, architecture records, or observed behavior;
4. papers or technical reports;
5. engineering practice articles;
6. clearly labeled inference.

For standards work, do not invent clause text, document status, publication dates, or authority. If evidence is missing, mark it as requiring human verification.

Use evidence-package work when external facts, standards metadata, literature, policy, market data, or vendor claims materially affect a downstream document. Evidence collection supports feasibility studies, technical proposals, standards work, and reviews, but it is not a mandatory first stage for every task.

Source authority and evidence state are separate dimensions. Record the highest state actually established: documentation claim, source implementation, static configuration, final generated or effective configuration, runtime state, or business/production acceptance. A lower state never proves a higher one. If the evidence supports retaining the current state, a bounded no-change conclusion is valid and should not be replaced with manufactured optimization work.

## Public Configuration Posture

Public templates must separate containment boundaries from explicit capability choices:

- `workspace-write` rather than default full access or Windows elevation;
- explicit opt-in for full access;
- no real credentials;
- no private relay endpoints;
- no unverified model or package claims as defaults;
- clear disclosure that live search, Memories, and full shell-environment inheritance are reviewed, opinionated choices that users must evaluate before merging.

## Periodic Review

Rules that compensate for model limitations should be reviewed after major model or tool releases.

Rules that encode project-inherent document-delivery discipline should remain stable unless the project operating model changes.

## Deliberate Repetition Across Rule Layers

The Codex and Claude global templates and the shared project template repeat three rules word for word: validate the shortest path first, reuse existing gates before adding broad verification work, and handle a blocked primary path without peripheral compensation. This is a deliberate exception to keeping one authoritative source per rule.

Each layer must stand alone. Global rules apply in projects that never install the shared project core, and a team can adopt the project core without any member's personal global rules. When both layers are installed, the repetition adds about 1 KB of identical guidance to the context of each session and cannot conflict.

Keep the copies identical within each language and change them together. The exception covers only these three rules; facts, decisions, and detailed workflows keep a single source. Revisit it if the copies need to diverge or if measured instruction size becomes a problem.

## Excluded Work

Deployment or release execution, deployment runbooks, and operational commands are outside the RD suite. A construction plan can describe deployment architecture. Repository maintainers use the separate [release checklist](release-checklist.md) to publish this framework. Implementation, test execution, and review remain subject to the authorization and evidence requirements of their own tasks.
