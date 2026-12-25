# Claude Code examples

Rules are in `../global/` and `../project/`; this directory holds separately selectable settings, MCP configuration, and prompts. It does not configure Claude web/desktop account instructions. See the [Claude guide](../README.md) and [installation map](../../docs/installation.md).

| Source | Native destination / use |
|---|---|
| [settings.example.json](settings.example.json) | Review and merge into `~/.claude/settings.json` |
| [settings.project.example.json](settings.project.example.json) | Review and merge into `{project}/.claude/settings.json` |
| [mcp.example.json](mcp.example.json) | Review and merge into `{project}/.mcp.json` |
| [PROMPTS.md](PROMPTS.md) | Claude Code task prompts; select the local or account-synced Skill name |

Back up existing files and merge selected keys. JSON does not accept comments. Project-local personal overrides belong in `.claude/settings.local.json` and should stay out of Git. User/local MCP definitions use `~/.claude.json`, managed through `claude mcp`; `mcpServers` does not belong in settings JSON. [Settings scopes](https://code.claude.com/docs/en/settings), [MCP scopes](https://code.claude.com/docs/en/mcp)

## Core settings

The user example chooses `opus` and sets `high` for `claude-opus-5-5` in `modelSettings`, one level above Claude Code's `medium` default for that model. The official effort table describes `high` for work where verification matters or edge cases are likely, which fits review and design tasks. This is a deliberate choice, not a measured optimum: the 2026-12-14 comparison in the [compatibility record](../../docs/compatibility.md) found no benefit from `xhigh` on four RD evals, and `medium` has not been compared. Running `/effort` with a level saves that level over this entry; press `s` in its slider to change only the current session. Confirm account/provider access. The alias can move to a newer model. The entry then no longer matches, and the new model silently runs at its own default effort until you add a key for its canonical ID. The [settings reference](https://code.claude.com/docs/en/settings-reference) documents `modelSettings` from v2.1.251, keyed by canonical model ID; alias, date-suffixed, and `[1m]` spellings map to the same entry. The published settings schema does not yet declare the field, so an editor schema warning does not show that it is invalid. A user-level top-level `effortLevel` does not apply to Opus 5.5, so it is not a substitute for this entry. `env.CLAUDE_CODE_SUBAGENT_EFFORT = "high"` runs subagents that name no effort of their own at `high`. It matches the main session today and keeps those subagents at `high` if you raise the per-model entry. Fork subagents keep the session level. A subagent definition's `effort`, a per-call `effort`, and `CLAUDE_CODE_EFFORT_LEVEL` take precedence; do not set `CLAUDE_CODE_EFFORT_LEVEL` when subagents should differ. The [environment-variable reference](https://code.claude.com/docs/en/env-vars), checked on 2026-12-14, documents the variable from v2.1.315 and excludes forks, forked skills and teammates; the [compatibility record](../../docs/compatibility.md) gives the bounded observations. Model choice, effort, context-window settings and actual backend identity are separate observations. [Official model configuration](https://code.claude.com/docs/en/model-config)

User settings protect common home-directory credentials. Project settings protect `.env`, `.env.*`, and `secrets/**`, with `Read(!.env.example)` placed after the broad `.env.*` denial in the same list so the public example remains readable. A negation cannot cancel a deny from another settings source. Existing Bash and PowerShell ask rules remain for commit, push, tag, publish, delete and uncommitted-work-discarding Git operations. These are tool permission guardrails, not OS isolation or protection against all wrapper scripts. In current releases, auto mode is the built-in starting mode for interactive terminal and VS Code sessions. Deny rules still block there, and ask rules that match a command's text, such as these Git rules, still prompt. Cloud threads in a Project and multi-repository hosted sessions do not apply a repository's permission rules. [Permission semantics](https://code.claude.com/docs/en/permissions)

Both settings examples retain attribution preferences and `enableAllProjectMcpServers = false`. The latter is an approval preference, not proof that a headless session cannot connect. Verify effective permissions and server status in the intended client.

## Recommended MCP pair

The example contains DeepWiki and Tavily using native HTTP entries:

- DeepWiki: public repository research through `https://mcp.deepwiki.com/mcp`, no API key. Verify important answers against the relevant source revision. [Official service](https://docs.devin.ai/work-with-devin/deepwiki-mcp)
- Tavily: web search and extraction through `https://mcp.tavily.com/mcp`, using `Authorization: Bearer ${TAVILY_API_KEY}`. The variable must be available to the client process; copying `.env` alone does not configure this HTTP connection. The service can expose additional research/crawl tools; invoke them only when the task needs them. [Official service and authentication](https://docs.tavily.com/documentation/mcp)

Configure credentials before copying the complete MCP example. For a DeepWiki-only installation, merge only that entry. Approve selected project servers through Claude Code's native flow. Reuse an existing account connector or plugin when it already supplies the service. See [credential setup](../../docs/installation.md#environment-variables).

For Tavily OAuth instead, remove its `headers` block and authenticate through `/mcp` in the target client. For user scope, add the server with `claude mcp add --scope user --transport http tavily https://mcp.tavily.com/mcp`, then complete OAuth. These instructions do not mean the repository has authenticated an account.

For the local Tavily alternative, replace that entry with the following, after checking Node.js/npm and the resolved package version:

```json
{
  "tavily": {
    "command": "npx",
    "args": ["-y", "tavily-mcp"],
    "env": {"TAVILY_API_KEY": "${TAVILY_API_KEY}"}
  }
}
```

Merge this entry under the existing `mcpServers` object. Some local server implementations load `.env` themselves; client environment inheritance is the explicit portable setup used here. [Claude environment expansion](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json)

Context7 is optional for library/SDK documentation; OpenAI Docs is valid in Claude for OpenAI research; Microsoft Learn is optional for Microsoft technologies. Browser MCPs are for tasks that need real page interaction. Add only the needed native entry; see [MCP routing](../../docs/mcp-routing.md).

## Optional settings, not universal defaults

Merge only the fragment that fits the target environment. The user example already defines `env` and `modelSettings`; add new keys inside those objects rather than replacing them, so `CLAUDE_CODE_SUBAGENT_EFFORT` and the per-model effort remain:

| Choice | Example | Scope and tradeoff |
|---|---|---|
| Native PowerShell tool | `"env": {"CLAUDE_CODE_USE_POWERSHELL_TOOL": "1"}` | Windows/provider-specific; often already enabled on current Windows clients. On other systems it requires `pwsh`. |
| Earlier bounded compaction | `"modelSettings": {"claude-opus-5-5": {"effortLevel": "high", "autoCompactWindow": 400000}}` | A workload trial, not an optimum. Keep existing per-model keys when merging. |
| Long foreground operations | `"env": {"BASH_DEFAULT_TIMEOUT_MS": "600000", "BASH_MAX_TIMEOUT_MS": "3600000"}` | Applies to Bash/PowerShell and permits longer waits. Use only for workloads that need it. |
| Agent Teams | `"env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"}` | Experimental, disabled by default; opt in deliberately. |
| Bash sandbox | `"sandbox": {"enabled": true, "allowUnsandboxedCommands": false, "failIfUnavailable": true}` | macOS, Linux and WSL2 only. Leave it out of settings used on native Windows, where Claude Code does not start with this fragment. The OS limits the files and hosts each command and its child processes can reach, which permission rules cannot see. It catches mistakes but is not a security boundary. Strict mode blocks retries outside the sandbox; Git over SSH stops working and some test services need setup. |
| Auto mode trust | `"autoMode": {"environment": ["$defaults", "{trusted source-control organization and its repositories}"]}` | User or managed settings only. Keep `"$defaults"` in every array you set; without it your entries can replace the built-in rules. It tells the classifier what you trust and does not make an untrusted repository or package safer. |

`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` can lower the trigger percentage but cannot raise it above the model's default threshold. Do not combine a copied percentage and window without understanding their interaction. Personal status lines, plugins, theme and timezone are not public requirements. See [environment variables](https://code.claude.com/docs/en/env-vars) and [compaction](https://code.claude.com/docs/en/model-config#context-window-and-auto-compaction). The sandbox and `autoMode` keys follow the [sandboxing guide](https://code.claude.com/docs/en/sandboxing) and [settings reference](https://code.claude.com/docs/en/settings-reference), checked on 2026-12-24.

## Verification and recovery

Parse JSON and check the selected keys against the current official contracts. Run `claude doctor` and inspect `/status`, `/model`, `/permissions`, and `/mcp` in a fresh intended session. A successful `-p` request alone does not prove every setting loaded: Claude can skip invalid settings in non-interactive mode. Check MCP connection, tool discovery and one bounded public-data call separately. [Settings diagnostics](https://code.claude.com/docs/en/settings)

Before claiming permission enforcement, test synthetic denied and allowed files without real credentials. Restore only the keys introduced by the trial, preserving later user edits; disconnect an added MCP through the native client flow. The [compatibility record](../../docs/compatibility.md) states which checks were actually completed in this repository.
