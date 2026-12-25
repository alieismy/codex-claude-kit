# Claude Guide

Claude Code is the primary Claude entry point in Codex & Claude Kit. This adapter maps the shared document-delivery model to native rules, selected settings/MCP examples, prompts, and a deliberate Skill source. Claude web/desktop instructions and applicable Skills are also maintained. Codex retains the most extensive configuration examples; platform capabilities are not identical.

Use the [Claude Code prompt templates](examples/PROMPTS.md) for local or account-synced Skill calls. For Claude web/desktop personalization, see the separate [Instructions for Claude profile](../docs/claude-personalized-instructions.md); its account setting is distinct from local `CLAUDE.md` rules. The [claude.ai upload workflow](#claudeai-skill-upload) covers account Skills. These entry points do not establish complete runtime coverage across Claude products.

This adapter follows Anthropic's Claude Code documentation for [memory](https://code.claude.com/docs/en/memory), [settings](https://code.claude.com/docs/en/settings), [permissions](https://code.claude.com/docs/en/permissions), and [skills](https://code.claude.com/docs/en/skills), re-checked on 2026-09-04; the memory page was re-checked on 2026-10-01 for `AGENTS.md` support. All four pages, plus the [settings reference](https://code.claude.com/docs/en/settings-reference), were re-checked on 2026-11-10 (UTC) for the permission, `modelSettings`, and `AGENTS.md` import statements below.

## Current Status

```text
claude/
  global/CLAUDE.md.template
  project/CLAUDE.md.template       # @AGENTS.md + Claude-specific guidance
  examples/README.md
  examples/settings.example.json
  examples/settings.project.example.json
  examples/mcp.example.json
  examples/PROMPTS.md
```

The shared project core is `codex/project/AGENTS.md.template`; Skills live only in `skills/`. Source templates are inactive: remove `.template` when installing. Choose rules, settings, MCP, and Skills separately rather than copying an adapter directory. See the [source-to-destination map](../docs/installation.md#source-and-destination-map) and [migration guide](../docs/layout-migration.md).

Project settings retain secret-path Read denials and dangerous-command ask guardrails. The ordered `.env.*` match followed by the `!.env.example` exception preserves an example file only within that same permission list; it cannot cancel a deny from another settings source. In synthetic Claude Code `2.1.321`, `2.1.322`, and `2.1.328` probes, the Read denial also refused built-in Edit and Write on the matching path; NotebookEdit was not refused by the rule and failed only because it requires a prior Read. The official documentation does not state these effects or when they began, so recheck them after upgrades. Scripts that read files themselves are not covered, and the rules do not establish Windows sandbox isolation. Use Claude Code `2.1.325` or later before relying on these guardrails: `2.1.319` fixed Bash deny and ask rules missing commands with quoted words, `2.1.321` fixed deny rules missing files that `cp` or `mv` writes into a directory, `2.1.323` fixed a case where Write and Edit could write to a path covered by a `Read` deny rule, and `2.1.325` fixed relative rules such as `Read(.env)` no longer covering the project after a `cd`. On `2.1.322`, a probe that first changed directory read and overwrote the protected `.env`; `2.1.328` refused both. See [compatibility](../docs/compatibility.md). The user settings example supplies `opus`, per-model `high` reasoning for `claude-opus-5-5`, `high` effort for subagents that set no level of their own, attribution, user credential-path protection, and MCP approval preferences. Recheck the `modelSettings` key when the model alias changes; `enableAllProjectMcpServers=false` does not prove a headless session cannot connect to project MCP. [Official settings](https://code.claude.com/docs/en/settings), [MCP](https://code.claude.com/docs/en/mcp)

The project MCP example defines DeepWiki and Tavily HTTP services for public-repository understanding and web search/extraction. Merge it into project-root `.mcp.json` only after configuring authentication, reviewing data flow, and selecting the intended approval scope. Claude MCP has no Codex-style `enabled` field; merge only the desired entry when using one service. User and local MCP definitions live in `~/.claude.json`, managed with `claude mcp add --scope user` or `--scope local`, not in settings JSON. See the [examples guide](examples/README.md) and [MCP routing](../docs/mcp-routing.md). A static example does not establish a successful runtime connection.

## Installation

Global rules install to `~/.claude/CLAUDE.md`; merge the user settings example into `~/.claude/settings.json`. The project recipe installs only the shared core, thin adapter, and settings, without default project Skills.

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

Install the shared project core and the Claude Code project adapter. If the target already has `AGENTS.md` (for example from the Codex installation), keep it and merge instead of overwriting:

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

If the destination files already exist, merge manually. Do not blindly overwrite existing Claude Code memory, settings, or skills.

If a non-empty `AGENTS.override.md` exists, the recipe stops before installing the adapter. Merge that effective Codex source deliberately and select the matching Claude import (for example `@AGENTS.override.md`) before continuing; Claude does not discover override files automatically. An existing empty `AGENTS.md` also requires manual repair.

Bash project installation runs in a subshell; guard failures leave the parent interactive shell available. Windows users can use the [native PowerShell recipe](../docs/installation.md#windows-powershell-project-installation).

## Shared Project Core

`project/CLAUDE.md.template` is a thin adapter. Its `@AGENTS.md` line imports the shared project core from `codex/project/AGENTS.md.template`; the rest contains only Claude Code-specific guidance. Change project-wide behavior in `codex/project/AGENTS.md.template`, not in the adapter.

Claude Code v2.1.277 and later can read `AGENTS.md` directly, but by default only when no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` is present; setting **Project instructions** to `claude-md-and-agents-md` loads both together. Because this adapter ships a `CLAUDE.md`, the explicit import keeps `AGENTS.md` loaded whenever that `CLAUDE.md` loads, including on earlier versions and in sessions that cannot read `AGENTS.md` directly, and never loads the file twice ([memory documentation](https://code.claude.com/docs/en/memory#agents-md), checked 2026-10-01 and rechecked 2026-11-10). Use the import rather than a symlink on Windows. Run `/memory` or `/context` in a new session to confirm that both files loaded.

The import shares textual instructions only; it does not replace Claude Code settings, permissions, hooks, Skill discovery, or other platform controls. Imported content still consumes context.

<a id="claudeai-skill-upload"></a>

## claude.ai Skill Upload

Use this path when the RD Skills should follow your Claude account into claude.ai chat, Cowork, and Claude Code instead of being installed per project. Uploaded Skills are saved to the account; Claude Code signed in with that account downloads them to `~/.claude/skills/synced/` as `anthropic-skills:rd-*` ([Claude Code skills](https://code.claude.com/docs/en/skills), checked 2026-10-09). An upload that claude.ai stores as a plugin syncs instead to `~/.claude/plugins/synced/` and is invoked as `/rd-*:rd-*`, such as `/rd-test:rd-test` ([plugin loading](https://code.claude.com/docs/en/plugins/loading), checked 2026-12-25). The documentation does not say which uploads become plugins, so use the full name that `/skills` lists.

```powershell
pwsh -File ./scripts/package-claude-ai-skills.ps1 -Language en            # all sixteen archives
pwsh -File ./scripts/package-claude-ai-skills.ps1 -Language en -Changed   # compare with local last-synced copies only
```

- The script packages the fifteen specialists and explicit `rd-delivery` orchestrator from the selected language's canonical `skills/` or `zh-CN/skills/` source into `.tmp/local/claude-ai-skills/<language>/rd-*.zip`. It creates one archive per selected Skill, with the Skill folder at the archive root, and omits repository evals and Codex metadata. `manifest.json` records the source commit and archive hashes. [Claude ZIP layout requirements](https://claude.com/docs/skills/how-to#package-your-skill)
- It refuses uncommitted changes under the source tree so each upload maps to a commit; pass `-AllowDirty` for a trial package. A resolvable source commit is still required: `-AllowDirty` permits uncommitted changes, not an invalid or unborn `HEAD`.
- Output must be separate from both canonical language trees and the read-only synced input. The packager refuses linked output paths, invalidates the previous manifest, and clears current managed archives. The packager warns about legacy `rd-review.zip` and `rd-functional-test.zip` and preserves both for rollback. Use only the files listed in the new `manifest.json`. If cleanup fails, resolve the reported file conflict and rerun before using the resulting upload set.
- `-Changed` compares the runtime payload with the copies Claude Code last synced in `~/.claude/skills/synced/` and `~/.claude/plugins/synced/`. Sign in to the intended account and keep skill sync on. The comparison checks frontmatter `name` and `description` by value and the remaining payload byte for byte. A Skill with more than one synced copy counts as current only when every copy matches. Pass `-SyncedRoot` with one account directory from either tree when more than one synced account exists. A legacy `rd-review` or `rd-functional-test` in the selected sync root prompts a warning. Account changes are handled on claude.ai.
- Open [your Skills in claude.ai](https://claude.ai/customize/skills/yours). In the desktop app, choose **Customize > Skills**, or **Plugins** when that is the entry shown. Select **Add > Upload skill**. If **Upload skill** is missing from **Add**, select **Upload plugin**. Add a ZIP and complete **Upload** if the page presents that button. Enable the uploaded Skill and confirm the account shows one intended version for its name. [Claude upload instructions](https://claude.com/docs/skills/how-to#upload-the-skill)
- Keep one source per environment. A project `.claude/skills/rd-*` or personal `~/.claude/skills/rd-*` copy does not hide the synced Skill: both load, the local copy takes `/rd-*`, and the synced copy remains available as `/anthropic-skills:rd-*`, or `/rd-*:rd-*` for a plugin copy. When using uploaded Skills, keep the project-rule recipe Skill-free and do not separately install local fallback copies.

### Migrate retired account Skills

1. Preserve the prior release ZIPs or source revision and any account-specific customizations before packaging. Package the current suite and upload the desired new Skills. Use `rd-doc-review` for documents and `rd-code-review` for diffs.
2. In the intended account's Skill list, enable the new names and turn off each old entry only after confirming its replacement (`rd-review` → `rd-doc-review`, `rd-functional-test` → `rd-test`). Retaining the disabled entry gives you a rollback option. The account is the source for these changes. [Claude Code account sync](https://code.claude.com/docs/en/skills#skills-synced-from-claudeai)
3. Wait for sync in Claude Code, then check the names in `/skills`; account Skills appear under **claude.ai sync**. Try `/anthropic-skills:rd-doc-review` on a small document and `/anthropic-skills:rd-code-review` on a small diff. Try `/anthropic-skills:rd-test` for a unit test plan. For plugin copies, use `/rd-doc-review:rd-doc-review` and the matching names. Change saved prompts and account instructions that use the retired name. After sync, use `-Changed` to compare the local downloaded payloads. Check the active set separately in claude.ai and resume local migration only for any deliberately installed local copies.
4. For rollback, re-enable the retained prior entry or upload the preserved prior archive, turn off only the new entries you are reverting, and restore the matching prompts and instructions. After sync, check the account and discoverable names again. Use the [local migration procedure](../docs/installation.md#migrate-from-rd-review) for local directories.

## Support and verification scope

This adapter provides native user/project rules, selected settings/MCP entry points, and a deliberate Skill source. Import syntax, carrier locations, and Skill scopes are checked against official documentation. Current source-maintenance isolation has only bounded Claude CLI fixture verification; it does not establish complete instructions, configuration, MCP, or account acceptance. Report static gates, packaging comparison, and real client results separately; see [compatibility](../docs/compatibility.md).

Project permissions are guardrails. Wrapper/compound-command interception, MCP connections, current remote account state, interactive menus, and business acceptance require target-environment checks. Recheck relevant carriers and versions when changing `CLAUDE.md`, settings, or Skills; do not derive Claude behavior from another product's results. After changing models, run `/doctor prompt-audit` (Claude Code v2.1.283 or later) in the target session. It reports instructions written for older models, missing references and contradictions, and changes nothing until you apply its edits ([memory documentation](https://code.claude.com/docs/en/memory), checked on 2026-12-24).

## Local fallback and verification boundaries

Account upload serves Claude desktop/chat and Claude Code signed in with that account. Project/team or account-independent environments can still install from `skills/` into `.claude/skills/` or `~/.claude/skills/`; see [optional installation](../docs/installation.md#optional-projectteam-and-claude-code-local-fallback). Prefer the account name, `/anthropic-skills:rd-*` or `/rd-*:rd-*` for a plugin copy; use `/rd-*` when a local fallback was deliberately selected. Synced caches are read-only comparison targets, never editable packaging sources. Layout migration neither uploads account Skills nor changes personal installations, and does not establish complete client acceptance.
