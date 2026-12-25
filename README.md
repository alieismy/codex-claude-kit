# Codex & Claude Kit

[![Latest release](https://img.shields.io/github/v/release/alieismy/codex-claude-kit?label=Release&logo=github&color=2563eb)](https://github.com/alieismy/codex-claude-kit/releases/latest)
[![MIT license](https://img.shields.io/github/license/alieismy/codex-claude-kit?label=License&color=15803d&logo=spdx&logoColor=white)](LICENSE)
[![PR validation](https://github.com/alieismy/codex-claude-kit/actions/workflows/validate.yml/badge.svg?event=pull_request)](https://github.com/alieismy/codex-claude-kit/actions/workflows/validate.yml)
[![16 RD Skills](https://img.shields.io/badge/RD%20Skills-16-7c3aed?logo=markdown&logoColor=white)](#skills)

**English** · [简体中文](zh-CN/README.md) · [What’s inside](#inside) · [Roles & workflows](#skills) · [Examples](#examples) · [Setup](#setup)

**Global rules, shared project rules, 16 RD Skills and configuration examples for Codex and Claude Code.** Use the kit to describe a feature, design a system, implement a change or review the evidence that it works.

Use the parts you need. You can install Skills on their own, share project rules between clients, or keep your current setup and borrow a prompt.

<a id="inside"></a>
<a id="architecture"></a>

## What’s inside

| Component | What you can do | Explore |
|---|---|---|
| **Global rules** | Set your preferred language, how to handle uncertainty, when to ask questions and which actions require approval. | [Codex](codex/global/AGENTS.md.template) · [Claude Code](claude/global/CLAUDE.md.template) |
| **Project rules** | Define which requirements govern the work, how to preserve existing changes and which checks must pass before delivery. | [Shared project rules](codex/project/AGENTS.md.template) · [Claude adapter](claude/project/CLAUDE.md.template) |
| **RD Skills** | Choose a workflow for requirements, architecture, UI/UX, implementation, review, testing, diagnosis or technical writing. | [16 Skills by role](#skills) · [Usage guide](docs/user-skills-guide.md) |
| **Configuration examples** | Review model choices, sandbox settings, tool permissions and Model Context Protocol (MCP) connections before configuring a client. | [Codex TOML](codex/examples/README.md) · [Claude JSON](claude/examples/README.md) · [MCP](docs/mcp-routing.md) |
| **Task prompts** | Start a task with the input, scope, expected result and checks already spelled out. | [Codex prompts](codex/examples/PROMPTS.md) · [Claude Code prompts](claude/examples/PROMPTS.md) |

The kit has **three layers**. Global rules follow you across projects, project rules describe how one team works, and a Skill supplies the method for a specific task. Configuration sets tool permissions. A prompt tells the agent what you need now.

<a id="skills"></a>
<a id="skill-reference-fifteen-specialists-and-one-explicit-orchestrator"></a>

## Who this is for

The 15 specialist Skills work independently. If you cover several roles, choose the Skill that fits your current task.

| Role | Typical request | Skills to use |
|---|---|---|
| **System designer** | Write a software design for a batch operation. Define API responses, screen states, keyboard focus and recovery after a timeout. | [rd-design](skills/rd-design/SKILL.md) · [rd-ui-ux](skills/rd-ui-ux/SKILL.md) |
| **System architect** | Decide whether a service can meet its targets. Compare synchronous processing with a queue and document the trade-offs. | [rd-feasibility](skills/rd-feasibility/SKILL.md) · [rd-solution](skills/rd-solution/SKILL.md) |
| **Software engineer** | Trace an existing flow, plan a compatible change or implement a feature from product requirements and check the result. | [rd-codebase](skills/rd-codebase/SKILL.md) · [rd-dev-plan](skills/rd-dev-plan/SKILL.md) · [rd-implement](skills/rd-implement/SKILL.md) |
| **Product manager or analyst** | Turn interview notes into a product requirements document (PRD) with priorities, open decisions and acceptance criteria. | [rd-requirement](skills/rd-requirement/SKILL.md) |
| **Reviewer** | Find contradictions in a design or test report, or check a code diff against the approved behavior. | [rd-doc-review](skills/rd-doc-review/SKILL.md) · [rd-code-review](skills/rd-code-review/SKILL.md) |
| **Test engineer or developer** | Design a regression test, retest a fix on a named build or investigate an intermittent failure. | [rd-test](skills/rd-test/SKILL.md) · [rd-diagnose](skills/rd-diagnose/SKILL.md) |
| **Researcher, standards author or technical writer** | Verify a claim against its sources, revise a normative clause or write a decision brief. | [rd-research](skills/rd-research/SKILL.md) · [rd-specification](skills/rd-specification/SKILL.md) · [rd-writing](skills/rd-writing/SKILL.md) |

**Leading a delivery across stages?** The 16th Skill, [rd-delivery](skills/rd-delivery/SKILL.md), tracks decisions, deliverables, checkpoints and handoffs when you explicitly request coordination. Plain language is enough. Asking for several outputs alone does not trigger it.

<a id="examples"></a>

## Usage examples

### Share rules across projects and clients

Suppose you work in two repositories. In both, you want the agent to identify unverified claims. Only the billing service requires a compatibility check for older clients.

- Put the evidence requirement in your **global rules**.
- Put the compatibility requirement in the billing repository’s **project rules**. Codex reads `AGENTS.md`. The supplied Claude Code `CLAUDE.md` imports the same rules through `@AGENTS.md`.
- For a specific review, open a checkout with pending changes in Claude Code and try this prompt with the local Skill.

```text
/rd-code-review Review the working tree against HEAD. Can the previous
client still read the new response? Cite the relevant code and tests.
Separate verified findings from open questions. Do not edit files.
```

### Compare configuration examples before adopting them

Open the root of this repository in either client. You can try this prompt without installing any Skills.

```text
Read codex/examples/config.project.example.toml and
claude/examples/settings.project.example.json. What would restrict shell
network access in Codex? Which Git operations would prompt in Claude Code?
Explain the examples only. Do not change settings or run Git commands.
```

The [Codex example](codex/examples/config.project.example.toml) sets `network_access = false` for the workspace sandbox. The [Claude example](claude/examples/settings.project.example.json) asks before matching commands such as `git commit` and `git push`. Check effective permissions separately in your own session.

### Take one feature from a requirement to a test

In this example, an operator reviews up to five records at once. The operator can retry **only confirmed failures**. Pick the prompt that matches your task. These examples use Codex CLI syntax.

**Requirements** · Make the acceptance rule explicit.

```text
$rd-requirement Draft a short PRD for reviewing 1–5 records at once.
Only confirmed failures may be retried. Give acceptance criteria for mixed
outcomes and list decisions still needed from the product owner.
```

**Architecture** · Compare two ways to handle slow operations.

```text
$rd-solution For batches of up to five records, compare waiting for all
results with returning a batch ID for later lookup. Consider latency,
recovery after a timeout and compatibility with existing clients.
```

**Software design** · Suppose the team chose status lookup. Define how to handle an unknown outcome.

```text
$rd-design Only confirmed failures may be retried. A timeout leaves the
outcome unknown. Specify the per-record response, status lookup and retry
conditions. Explain how the client recovers if a response is lost. Design only.
```

**Implementation** · Use this when you are ready to change the retry handler in your project.

```text
$rd-implement Apply the approved PRD rule to the existing retry handler.
Submit only records with a confirmed failure. Preserve the public API.
Add a regression test for mixed outcomes and report the checks you ran.
Do not commit.
```

**Testing** · Try this self-contained example without changing files.

```text
$rd-test Design one test only. A succeeded, B failed and C timed out with
an unknown outcome. Only confirmed failures may be retried. What should
the retry request contain? Give the expected IDs and test status. Do not run it.
```

**Expected result** · The request contains only `B`. The test is **not run**. A timeout leaves C's outcome unknown. Check the client's invocation details to confirm which Skill it used.

[Full worked example](docs/rd-engineering.md#worked-example) · [Implementation and review prompts](docs/user-skills-guide.md#rd) · [Prompt index](PROMPTS.md)

<a id="setup"></a>

## Quick start

The English root is the canonical source. [`zh-CN/`](zh-CN/README.md) provides the translated rules, Skills, configuration examples and guides. Both clients use the same Skill sources.

### Get the kit

For local use, extract the [latest release](https://github.com/alieismy/codex-claude-kit/releases/latest) or clone the default branch. **For Claude account uploads, use a Git clone.** The packager records the source commit, which a source ZIP lacks.

```sh
git clone https://github.com/alieismy/codex-claude-kit.git
cd codex-claude-kit
```

### Choose rules and settings

- **Rules** · Personal rules go in `$CODEX_HOME/AGENTS.md` (default `~/.codex/AGENTS.md`) or `~/.claude/CLAUDE.md`. For project rules, use the [installation map](docs/installation.md#source-and-destination-map) and remove `.template`. Back up and merge existing files. If `AGENTS.override.md` is active, [check which rules Claude should import](claude/README.md#installation).
- **Client settings** · The [Codex user example](docs/codex-configuration-guidance.md) uses `workspace-write`, enables live search and Memories, and explicitly filters inherited shell variables by name. A separate example covers full access. External MCP servers are disabled in the user example. Review permissions and [environment variables](docs/installation.md#environment-variables) before enabling tools in either client.

The root `AGENTS.md` and `.claude/settings.json` in this repository are for maintaining the kit. Use the linked templates for your own projects.

### Install and verify Skills

Run the following commands in **PowerShell 7** from the repository root. For Bash or a project-only installation, see the [installation guide](docs/installation.md#skills).

> **Upgrading?** Review local edits first. The installer backs up existing copies under `~/.agents/backups/` before replacing the 16 managed Skills. Use one language per destination. Legacy directories stay in place. [Migrate](docs/installation.md#migrate-from-rd-review) `rd-review` to `rd-doc-review` and the preview’s `rd-functional-test` to `rd-test`.

**Codex** · Install for your user in `~/.agents/skills/`.

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language en
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -CheckOnly
```

**Claude Code** · For a local installation in `~/.claude/skills/`, use the commands below. If you use account sync, follow the [claude.ai upload guide](claude/README.md#claudeai-skill-upload) instead. Avoid installing both copies.

```powershell
$dest = Join-Path $HOME '.claude/skills'
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -DestinationRoot $dest
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -DestinationRoot $dest -CheckOnly
```

`-CheckOnly` compares installed files with the selected source. To check discovery, open a fresh client session and find `rd-test` in `/skills`.

| Client | Start the test example with |
|---|---|
| Codex CLI | `$rd-test` |
| Claude Code with local Skills | `/rd-test` |
| Claude Code with account sync | `/anthropic-skills:rd-test` |
| Claude Code with an account plugin | `/rd-test:rd-test` |

[Teams using both clients](docs/installation.md#mixed-client-teams) can share project rules. For project Skills, Codex uses `.agents/skills/` and Claude Code uses `.claude/skills/`. See [troubleshooting](docs/user-skills-guide.md#trouble) if an entry is missing or duplicated.

### Web and desktop

For Claude web and desktop, see [account instructions in English](docs/claude-personalized-instructions.md) and [Skill uploads](claude/README.md#claudeai-skill-upload). ChatGPT web has a [separate custom instruction guide](docs/personalized-custom-instructions.md). Account instructions do not grant local tool access. Deployment, publication and account changes require separate authorization.

## Validation

For contributors, use Python 3.9+ in an isolated environment and PowerShell 7. Run from the repository root.

```powershell
python -m pip install -r requirements-validation.txt
pwsh ./scripts/validate.ps1
pwsh ./scripts/test-validator.ps1
git diff --check
```

<details>
<summary>Installation, packaging, offline pilot and release checks</summary>

Run the relevant isolated tests when changing the installer, packager or [Jev pilot](docs/jev-pilot.md).

```powershell
python scripts/test-skill-installation.py
python scripts/test-skill-packaging.py
python scripts/test-jev-pilot.py
```

Use `--allow-dirty` only for local packaging trials with uncommitted Skill changes. Before publishing, run `pwsh ./scripts/validate-release.ps1` to compare the official Codex schema and strict-load the configuration examples with the matching CLI. See the [release checklist](docs/release-checklist.md).

</details>

Repository checks validate files and contracts. See [compatibility and client observations](docs/compatibility.md) for the scope of actual runs.

## Help and project information

- [User guide](docs/user-skills-guide.md) · [Design decisions](docs/rd-skills-assessment.md) · [Layout changes and retired Cursor support](docs/layout-migration.md)
- [Issues](https://github.com/alieismy/codex-claude-kit/issues) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

This independent project is [MIT licensed](LICENSE) and unaffiliated with OpenAI or Anthropic. See [attribution and third-party notices](ATTRIBUTION.md). Thanks to the [LINUX DO](https://linux.do/) community for discussion and feedback.
