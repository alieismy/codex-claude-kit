# Installation

codex-claude-kit provides configuration, rule, instruction, prompt, and Skill templates. Codex and Claude Code are the primary entry points; applicable Claude web/desktop instructions and Skills, plus ChatGPT web custom instructions, are also supported. Review and merge each asset into its intended scope rather than overwriting existing files blindly.

## Source and destination map

Choose rules, settings/MCP, and Skills independently. Source templates are inactive: remove `.template` on installation, and merge existing destinations after a verified backup. For Chinese, prefix source paths below with `zh-CN/`, except the shared English-only Claude account-instruction profile at `docs/claude-personalized-instructions.md`. Do not copy source directories recursively or use an account-synced cache as a source.

| Surface | Source | Native destination |
|---|---|---|
| Shared project rules | `codex/project/AGENTS.md.template` | `{project}/AGENTS.md` |
| Codex global rules | `codex/global/AGENTS.md.template` | `{CODEX_HOME}/AGENTS.md` (default `~/.codex`) |
| Codex user configuration | `codex/examples/config.example.toml` | `{CODEX_HOME}/config.toml` |
| Codex project configuration | `codex/examples/config.project.example.toml` | `{project}/.codex/config.toml` (trusted project) |
| Claude global/project rules | `claude/{global,project}/CLAUDE.md.template` | `~/.claude/CLAUDE.md`; `{project}/CLAUDE.md` |
| Claude user/project settings | `claude/examples/{settings,settings.project}.example.json` | `~/.claude/settings.json`; `{project}/.claude/settings.json` |
| Claude project MCP | `claude/examples/mcp.example.json` | `{project}/.mcp.json` |
| Claude Code prompts | `claude/examples/PROMPTS.md` | Selected task-starting prompts; not always-loaded rules |
| Claude account instructions | `docs/claude-personalized-instructions.md` | Claude web/desktop account instructions |
| ChatGPT web instructions | `docs/personalized-custom-instructions.md` | ChatGPT web custom instructions |
| Local shared Skills | `skills/rd-*` | chosen user/project Skill root |
| Claude account Skills | `skills/rd-*`, via the upload packager | claude.ai Customize → Skills; Code receives account sync |

Claude user/local MCP lives in `~/.claude.json`, managed with `claude mcp add --scope user` or `--scope local`; it is not a settings JSON key. Select settings and MCP carriers/scopes separately; see the [Claude adapter](../claude/README.md). Repository relocation does not update personal installations; see [layout migration](layout-migration.md).

## Codex Rules

Install global rules:

```bash
codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$codex_home"
if [ ! -s "$codex_home/AGENTS.override.md" ] && [ ! -e "$codex_home/AGENTS.md" ]; then
  cp codex/global/AGENTS.md.template "$codex_home/AGENTS.md"
fi
```

Install project rules:

```bash
if [ ! -s /path/to/your-project/AGENTS.override.md ] && [ ! -e /path/to/your-project/AGENTS.md ]; then
  cp codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
```

If a destination has a non-empty `AGENTS.override.md`, that file is the effective instruction source at the same scope; create a separate backup and merge deliberately instead of creating an inactive `AGENTS.md`. If `AGENTS.md` already exists, back it up and merge only the relevant sections while preserving existing personal or project-specific constraints. Do not blindly replace an existing global file. The templates contain opinionated defaults for role, language behavior, reasoning depth, authorization, and delivery discipline; adapt them to the user, team, and repository. The English global template is language-neutral, while the `zh-CN/` template intentionally defaults to Simplified Chinese.

Codex loads the global and applicable project `AGENTS.md` chain independently of Skill selection. The global v7.8 template therefore keeps truthfulness, response modes, value-first execution, context health, execution efficiency and context hygiene, pre-output review, output rules, evidence-state boundaries, no-change legitimacy, bounded implementation discipline, existing-behavior and instruction-surface protection, validation-failure attribution, and a compact RD delivery baseline active even when no RD Skill is selected; a matching Skill adds the full specialist workflow rather than supplying the only copy of these controls.

Codex discovers the instruction chain once at the start of each run. At a given level, a non-empty `AGENTS.override.md` takes precedence over `AGENTS.md`; global guidance is loaded before project files from the repository root toward the working directory, so closer project guidance has higher precedence. Loading stops at `project_doc_max_bytes`, and changed instructions require a new run or session to take effect. See the official OpenAI documentation for [custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

The shared project template covers engineering and document delivery. It distinguishes design from implementation and task acceptance from standing quality gates. The RD suite adds specialist workflows for both documents and software changes. Install Skills separately and continue to use the project's executable checks.

### Verify instruction loading

Start a new non-interactive run from the repository root and ask it to report the global and project instruction sources it loaded:

```text
codex --sandbox read-only --ask-for-approval never exec "Summarize the current instructions and list their source files in precedence order."
```

Repeat from a nested directory when you need to verify a closer `AGENTS.md` or `AGENTS.override.md`:

```text
codex --cd path/to/nested-directory --sandbox read-only --ask-for-approval never exec "List the instruction sources you loaded in precedence order, then summarize the effective guidance."
```

`--sandbox read-only` requests a read-only policy. `--ask-for-approval never` disables approval prompts. Check that the sandbox can enforce the policy, especially on [native Windows](codex-configuration-guidance.md#optional-windows-mxc-preference).

Codex reads global instructions from `CODEX_HOME` when that environment variable is set; otherwise, the default is `~/.codex`. Start another new run after changing an instruction file because the chain is built once per run or launched TUI session. These checks establish only which sources the run reports and how it summarizes them; they do not guarantee future compliance and do not constitute runtime or business acceptance. See the official [`codex exec` reference](https://learn.chatgpt.com/docs/developer-commands#codex-exec) and [read-only non-interactive security combination](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations).

## Skills

### Adopt by deliverable

Start with the specialist responsible for the current deliverable. The suite contains fifteen specialists and `rd-delivery` for explicitly requested multi-stage or multi-document coordination. A single deliverable can go directly to its specialist. Use `rd-requirement` for a PRD, `rd-design` for software contracts, `rd-ui-ux` for interface and interaction design, `rd-implement` for code changes and developer checks, and `rd-test` for standalone test design, automation or acceptance evidence. Use `rd-doc-review` for independent document review and `rd-code-review` for independent diff review.

For an established project, preserve its governing documents, terminology, approvals, and working conventions. Try the appropriate specialist on one bounded real task, inspect its output and evidence limits, and expand use only where it helps. Research and review are useful entry points when those are the actual tasks, not mandatory prerequisites for every document.

The PowerShell installer manages all sixteen declared `rd-*` directories as a set. Begin by using a small part of the installed suite. Before combining clients, choose a source and scope for each and inspect actual discovery using the platform guidance below.

Reuse a deliberate user-level installation. Project/team installation and Claude Code local fallback are separate choices. For either retired Skill name, see [local migration](#migrate-from-rd-review). For Claude desktop/chat and Claude Code account sharing, see [claude.ai upload](../claude/README.md#claudeai-skill-upload).

### Skill sources and scope

The English `skills/` tree is the repository's canonical Skill source. `zh-CN/skills/` is its Simplified Chinese translation pack; a user-level copy under `~/.agents/skills/` (or `$HOME/.agents/skills/`) is an installed personal copy, not a second repository source. Install one deliberate source at one deliberate scope for each project. If the same Skill name exists in more than one discovered user or project directory, Codex does not merge the directories; selection and precedence can be ambiguous, so inspect the discovered copies and remove or relocate an unintended duplicate only with explicit authorization.

Before installing, record the language, source revision, destination scope, and current Skill set. Review existing destinations before replacing them. The installer backs up the managed directories. Personal Skills outside the declared suite keep their own sources and update procedures.

First-time global install with Bash.

```bash
(
skill_target="$HOME/.agents/skills"
mkdir -p "$skill_target"
for skill_source in skills/rd-*; do
  skill_name=$(basename "$skill_source")
  if [ -e "$skill_target/$skill_name" ]; then
    printf 'Refusing to overwrite existing Skill: %s\n' "$skill_target/$skill_name" >&2
    exit 1
  fi
done
cp -R skills/rd-* "$skill_target/"
)
```

On PowerShell, the preferred user-level installation is the verified installer:

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language en
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -CheckOnly
```

The installer manages only the sixteen declared `rd-*` directories, verifies a SHA-256 backup under `$HOME/.agents/backups`, stages and verifies the replacement, and compares every installed file with the staged source snapshot. For installation, the destination, generated backup directory, and both canonical language trees must be separate. `-BackupRoot` may be their common parent if the generated backup directory is separate. Linked paths and linked payloads are refused. A per-destination file lock prevents overlapping installer operations. `-CheckOnly` performs the final comparison without writing, permits comparison with a canonical source, and refuses an unresolved operation. Installation and `-CheckOnly` warn if they find an old `rd-review` or `rd-functional-test` directory in the destination and leave it in place.

Before replacement, the installer persists the original file hashes, originally absent directories, replacement hashes, and backup/staging locations. It moves complete target directories into the same-volume staging area before moving replacements into place; recursive cleanup happens after completion. Ordinary failures attempt a verified restoration. A killed process leaves the operation record in the destination, and a later install stops rather than treating the partial tree as a new baseline. Recover that recorded operation explicitly:

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -DestinationRoot 'path/to/your-project/.agents/skills' -Recover
```

Use the same destination as the interrupted install. Recovery reads its persisted backup location and needs neither the original `-Language` nor `-BackupRoot`. It supports pending records created by the former nine-Skill installer and the thirteen-Skill preview, verifies backups before changing targets, and refuses to overwrite later edits that match neither recorded tree. If an install was already verified and marked complete, recovery finalizes that operation. Repeating recovery after completion is a no-op. Keep the operation record, backup, and staging tree until recovery succeeds. The small lock file may remain after exit. Its presence alone is not an active lock. Close clients that might read or edit these Skills during replacement because switching the directory set is not atomic for unrelated readers. Process-interruption checks on Windows do not establish power-loss durability or network-filesystem guarantees.

First-time project install with Bash.

```bash
(
skill_target="/path/to/your-project/.agents/skills"
mkdir -p "$skill_target"
for skill_source in skills/rd-*; do
  skill_name=$(basename "$skill_source")
  if [ -e "$skill_target/$skill_name" ]; then
    printf 'Refusing to overwrite existing Skill: %s\n' "$skill_target/$skill_name" >&2
    exit 1
  fi
done
cp -R skills/rd-* "$skill_target/"
)
```

### Optional project/team and Claude Code local fallback

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -DestinationRoot 'path/to/your-project/.agents/skills'
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -DestinationRoot 'path/to/your-project/.agents/skills' -CheckOnly
# Claude Code local fallback: choose instead of account Skills where required
pwsh -File ./scripts/install-rd-skills.ps1 -Language en -DestinationRoot 'path/to/your-project/.claude/skills'
```

The selected language's shared Skill tree remains the source. Choose an owner for project/team updates and acceptance. Claude Code documents `.claude/skills`; do not claim `.agents/skills` is a common discovery root for Codex and Claude Code. A personal fallback can target `$HOME/.claude/skills`. Inventory same-name user/account/project sources before adding a copy; replace only within authorization.

<a id="migrate-from-rd-review"></a>

### Migrate retired review and test names

From the nine-Skill release, move document review from `rd-review` to `rd-doc-review` and use `rd-code-review` for code. From the thirteen-Skill preview, replace `rd-functional-test` with `rd-test`, which retains functional acceptance. The suite also adds `rd-codebase`, `rd-dev-plan` and `rd-diagnose`. Apply the following only to legacy names present at your chosen local destinations.

1. Record the prior source revision, language, and discovery roots. Close clients that may read or edit the Skills. If a previous operation is pending, run `-Recover` with its original destination before moving or replacing anything it recorded.
2. Back up each installed legacy Skill and the personal or project instructions and prompts that reference it. Put the backup outside all Skill discovery roots. Verify the backup matches the installed files and compare the old Skill with the prior source revision where available to identify local changes. Review which changes belong in the replacement workflow. The new installer's managed backup excludes both retired names.
3. Run the installer for the chosen language and destination, then repeat with `-CheckOnly`. Keep its backup location for rollback. After confirming the new tree, move each retired directory out of all Skill discovery roots into your archive. A rename within a discovered root can still leave a Skill discoverable. Update active rules, prompts, and personal Skill references to `rd-doc-review` for documents or `rd-code-review` for code, and to `rd-test` for testing. Keep historical references as evidence.
4. Start a new session in the target project. Use `/skills` or the Skill selector to check that the intended new copies appear and the legacy local copy no longer appears. Try `$rd-doc-review` in Codex or `/rd-doc-review` in local Claude Code on a small document, then try `rd-code-review` with the respective invocation syntax on a small diff. For test migration, request a test plan only and check that no execution is claimed. A successful `-CheckOnly` confirms installed files. The new session checks discovery and the chosen prompts exercise behavior.
5. For rollback after a completed installation, close the clients and check for edits made since installation. In the retained backup's `operation.json`, `originals` lists the directories that existed before installation. Archive each current directory listed in `replacements` outside all discovery roots, preserving any local edits. Restore each directory listed in `originals` in full from the verified backup. Merging trees could leave new files behind. If reverting to the old suite, restore the archived legacy directories and the prior rules and prompts. Compare with the recorded pre-install files, then verify again in a new session. Use `-Recover` only for a pending operation.

Claude account-synced Skills have their own [upload and migration steps](../claude/README.md#claudeai-skill-upload). Use the account's Skill controls for that copy.

### Mixed-client teams

No documented project Skill root serves both Codex and Claude Code. Codex reads repository `.agents/skills` and `$HOME/.agents/skills`; Claude Code documents `.claude/skills` and account-synced Skills, not `.agents/skills`. Choose one arrangement per project and record its language and source revision:

| Arrangement | Coverage | Cost |
|---|---|---|
| Project `.agents/skills`; Claude Code uses account Skills | Codex reads a repository-versioned copy; Claude Code uses account uploads | Claude Skill versions follow each member's account upload, not the repository revision |
| Project `.agents/skills` and `.claude/skills` from the same source revision | Codex and Claude Code each read their native project copies | Both copies must be updated and checked together |
| Project `.claude/skills` only | Claude Code reads project copies | Codex's documented roots do not include `.claude/skills`, so Codex members need a user-level installation |

The first arrangement matches the Claude adapter's account-Skill preference and keeps one project copy. Update each local copy with the installer and confirm it with `-CheckOnly`. Inventory same-name account/user/project sources before adding a personal `~/.claude/skills` fallback. Native discovery roots and account sync have separate contracts; static installation does not establish runtime selection. [Codex Skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code Skills](https://code.claude.com/docs/en/skills) (checked 2026-10-12)

## Codex Configuration

### Project configuration example

Use `codex/examples/config.project.example.toml` only for writable development in a trusted project. Merging it into `.codex/config.toml` can override a user's `read-only` sandbox and approval policy with `workspace-write` and `on-request`. It disables shell networking in that sandbox. Skip these overrides to preserve stricter settings or named permission profiles. Project trust does not authorize installation or deployment.

### User configuration example

The user example also requests `workspace-write` and routes eligible approvals to the user. If you rely on read-only access or named permission profiles, [review the permission settings](codex-configuration-guidance.md#instruction-and-permission-boundaries) before adopting any example. The following commands install the standard configuration only when no user file exists.

```bash
codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$codex_home"
if [ ! -e "$codex_home/config.toml" ]; then
  cp codex/examples/config.example.toml "$codex_home/config.toml"
fi
```

If `$CODEX_HOME/config.toml` already exists (default: `~/.codex/config.toml`), inspect it and merge only the relevant sections. Do not replace a working personal configuration blindly.

The standard example recommends `gpt-6.3-astra` at `xhigh` for the main agent and `high` for Plan mode. It sets `gpt-6.2-sol` at `high` as the subagent default and allows two open child threads. Confirm account access before use. The [examples guide](../codex/examples/README.md) explains model inheritance and when to use the base, project override or optional profile.

Review `web_search = "live"`, `features.memories` and shell inheritance for your workspace. The example starts from the full parent environment and explicitly sets `ignore_default_excludes = false` to filter names containing `KEY`, `SECRET` or `TOKEN`. Credentials under other names can still reach shell commands.

The full-access profile is opt-in:

```text
codex/examples/config.full-access.example.toml
```

Install this override as `$CODEX_HOME/full-access.config.toml`, then select it with `codex --profile full-access`. It relies on the reviewed base; project configuration and CLI overrides can still take precedence. See the [examples guide](../codex/examples/README.md) for the complete procedure. Do not use full access for untrusted repositories.

## Environment Variables

Select [DeepWiki/Tavily and any optional services](mcp-routing.md) first. The public DeepWiki endpoint requires no authentication; Tavily uses official OAuth or an environment-referenced Authorization header. User/project settings, MCP definitions, and the process environment are separate carriers to review and merge.

`.env.example` inventories variable names. It may be copied to an uncommitted `.env` for a tool that explicitly supports dotenv, but copying and filling it does not prove that Codex, Claude Code, or an arbitrary MCP loads it automatically. The Tavily local npm server's [current entry point](https://github.com/tavily-ai/tavily-mcp/blob/main/src/index.ts) calls `dotenv.config()`; its working directory and actual installed version still matter. This behavior does not establish dotenv loading for remote HTTP MCP or every client. The remote Tavily examples read `TAVILY_API_KEY` from the **client process environment** and need no local npm server.

Use an approved credential manager or private operating-system input mechanism to supply the variable to the process launching Codex/Claude Code. Keep actual keys out of shared JSON, TOML, URLs, and command history. Check presence without displaying the value:

```powershell
if ([string]::IsNullOrWhiteSpace($env:TAVILY_API_KEY)) {
    throw 'TAVILY_API_KEY is not available to this process.'
}
```

This checks only the current PowerShell process; it does not prove an already-running desktop client or server received the variable. Restart affected shells and clients after persistent environment changes. Desktop applications inherit their own parent process's environment; a terminal-only variable does not enter an existing application automatically. When choosing OAuth, follow the official client authentication flow instead of substituting an API key.

After reviewing credentials and data flow, set `enabled = true` only for selected Codex MCP entries. For Claude, merge only selected `mcpServers` definitions and follow the native approval flow. Inspect the server/tool list, then run one bounded read operation. Report parsing, authentication, connection, and actual tool-call results separately: listing does not prove Tavily authentication, and variable presence does not prove connectivity. See the [Codex examples](../codex/examples/README.md), [Claude examples](../claude/examples/README.md), and [Tavily documentation](https://docs.tavily.com/documentation/mcp).

## Simplified Chinese Pack

The Simplified Chinese translation pack is available under:

```text
zh-CN/
```

Install Chinese Codex rules:

```bash
codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$codex_home"
if [ ! -s "$codex_home/AGENTS.override.md" ] && [ ! -e "$codex_home/AGENTS.md" ]; then
  cp zh-CN/codex/global/AGENTS.md.template "$codex_home/AGENTS.md"
fi
if [ ! -s /path/to/your-project/AGENTS.override.md ] && [ ! -e /path/to/your-project/AGENTS.md ]; then
  cp zh-CN/codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
```

If a non-empty `AGENTS.override.md` exists at either scope, back up and merge that effective file rather than creating an inactive `AGENTS.md`. If `AGENTS.md` already exists, back it up and merge manually. Do not use the translation pack to overwrite personal or repository-specific rules.

Install Chinese shared skills:

```bash
(
skill_target="$HOME/.agents/skills"
mkdir -p "$skill_target"
for skill_source in zh-CN/skills/rd-*; do
  skill_name=$(basename "$skill_source")
  if [ -e "$skill_target/$skill_name" ]; then
    printf 'Refusing to overwrite existing Skill: %s\n' "$skill_target/$skill_name" >&2
    exit 1
  fi
done
cp -R zh-CN/skills/rd-* "$skill_target/"
)
```

Install Chinese Claude Code files (the project `CLAUDE.md` imports the shared `AGENTS.md`; keep and merge an existing `AGENTS.md` instead of overwriting it):

```bash
(
set -e
if [ -e /path/to/your-project/CLAUDE.md ] || [ -L /path/to/your-project/CLAUDE.md ] || [ -e /path/to/your-project/.claude ] || [ -L /path/to/your-project/.claude ]; then
  printf '%s\n' 'Stop: merge existing Claude project files manually before installing.' >&2
  exit 1
fi
if [ -s /path/to/your-project/AGENTS.override.md ]; then
  printf '%s\n' 'Stop: merge the effective override and select the Claude import target manually before installing.' >&2
  exit 1
fi
if [ -e ~/.claude/CLAUDE.md ] || [ -L ~/.claude/CLAUDE.md ]; then
  printf '%s\n' 'Stop: merge existing user-level Claude memory manually before installing.' >&2
  exit 1
fi
if [ ! -e /path/to/your-project/AGENTS.md ]; then
  cp zh-CN/codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
if [ ! -s /path/to/your-project/AGENTS.md ]; then
  printf '%s\n' 'Stop: the shared AGENTS.md import target must be non-empty.' >&2
  exit 1
fi
mkdir -p ~/.claude
cp zh-CN/claude/global/CLAUDE.md.template ~/.claude/CLAUDE.md
cp zh-CN/claude/project/CLAUDE.md.template /path/to/your-project/CLAUDE.md
mkdir -p /path/to/your-project/.claude
cp zh-CN/claude/examples/settings.project.example.json /path/to/your-project/.claude/settings.json
)
```

The English root remains the canonical baseline. Use `zh-CN/` as a translation pack and merge manually if destination files already exist.

## Claude Code Adapter

Install user-level Claude Code memory:

```bash
(
set -e
if [ -e ~/.claude/CLAUDE.md ] || [ -L ~/.claude/CLAUDE.md ]; then
  printf '%s\n' 'Stop: merge existing user-level Claude memory manually before installing.' >&2
  exit 1
fi
mkdir -p ~/.claude
cp claude/global/CLAUDE.md.template ~/.claude/CLAUDE.md
)
```

Install project-level Claude Code rules and settings without copying Skills. The project `CLAUDE.md` is a thin adapter that imports the shared project core with `@AGENTS.md`; if the target already has `AGENTS.md` (for example from the Codex installation), keep it and merge instead of overwriting:

```bash
(
set -e
if [ -e /path/to/your-project/CLAUDE.md ] || [ -L /path/to/your-project/CLAUDE.md ] || [ -e /path/to/your-project/.claude ] || [ -L /path/to/your-project/.claude ]; then
  printf '%s\n' 'Stop: merge existing Claude project files manually before installing.' >&2
  exit 1
fi
if [ -s /path/to/your-project/AGENTS.override.md ]; then
  printf '%s\n' 'Stop: merge the effective override and select the Claude import target manually before installing.' >&2
  exit 1
fi
if [ ! -e /path/to/your-project/AGENTS.md ]; then
  cp codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
if [ ! -s /path/to/your-project/AGENTS.md ]; then
  printf '%s\n' 'Stop: the shared AGENTS.md import target must be non-empty.' >&2
  exit 1
fi
cp claude/project/CLAUDE.md.template /path/to/your-project/CLAUDE.md
mkdir -p /path/to/your-project/.claude
cp claude/examples/settings.project.example.json /path/to/your-project/.claude/settings.json
)
```

If a non-empty `AGENTS.override.md` exists, the recipe stops before installing the adapter. Merge that effective Codex source deliberately and select the matching Claude import (for example `@AGENTS.override.md`) before continuing; Claude does not discover override files automatically. An existing empty `AGENTS.md` also requires manual repair.

If the target workspace already has `CLAUDE.md` or `.claude/`, merge manually. By default, Claude Code v2.1.277 or later reads `AGENTS.md` directly only when no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists in the working directory or above it; when **Project instructions** is set to `claude-md-and-agents-md`, Claude Code loads `CLAUDE.md` and `AGENTS.md` files together, directory by directory, so review any other `AGENTS.md` files in the target while merging. The explicit import also works on earlier versions and in sessions that cannot read `AGENTS.md` directly, and does not load `AGENTS.md` twice. Run `/memory` or `/context` in a new session to confirm that both files loaded.

Codex and Claude Code project rules have one shared source: change `codex/project/AGENTS.md.template` for project-wide behavior and `claude/project/CLAUDE.md.template` only for Claude Code-specific guidance. User settings can be merged from `claude/examples/settings.example.json`; project MCP can be merged from `claude/examples/mcp.example.json` into `.mcp.json`. Neither is enabled by the rules recipe.

### Windows PowerShell project installation

Run from this repository root with an existing target project directory. This project-only recipe preserves an existing shared core and stops before overwriting existing Claude files. Replace the target placeholder; merge existing files manually. `throw` stops the installation block while leaving an interactive PowerShell session available.

```powershell
& {
    $target = (Resolve-Path -LiteralPath 'path/to/your-project').Path
    if ((Test-Path -LiteralPath (Join-Path $target 'CLAUDE.md')) -or
        (Test-Path -LiteralPath (Join-Path $target '.claude'))) {
        throw 'Stop: merge existing Claude files manually before installing.'
    }
    $override = Join-Path $target 'AGENTS.override.md'
    if ((Test-Path -LiteralPath $override) -and (Get-Item -LiteralPath $override).Length -gt 0) {
        throw 'Stop: merge the effective override and select the Claude import target manually before installing.'
    }
    $core = Join-Path $target 'AGENTS.md'
    if (-not (Test-Path -LiteralPath $core)) {
        Copy-Item -LiteralPath 'codex/project/AGENTS.md.template' -Destination $core -ErrorAction Stop
    }
    if (-not (Test-Path -LiteralPath $core) -or (Get-Item -LiteralPath $core).Length -eq 0) {
        throw 'Stop: the shared AGENTS.md import target must be non-empty.'
    }
    Copy-Item -LiteralPath 'claude/project/CLAUDE.md.template' -Destination (Join-Path $target 'CLAUDE.md') -ErrorAction Stop
    New-Item -ItemType Directory -Path (Join-Path $target '.claude') -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath 'claude/examples/settings.project.example.json' -Destination (Join-Path $target '.claude/settings.json') -ErrorAction Stop
}
```

The Bash project recipes run in a subshell so a guard's `exit 1` stops the installation block rather than the parent interactive shell. The commands still require Bash (for example Git Bash on Windows); the PowerShell recipe above uses native cmdlets. After installation, verify the non-empty core, the `@AGENTS.md` import and settings; verify Skills separately for the chosen source/scope. Roll back only files newly created by this installation after checking for subsequent edits; restore any deliberately merged files from their pre-install backup.
