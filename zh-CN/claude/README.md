# Claude 简体中文使用说明

Claude Code 是 Codex & Claude Kit 的主要 Claude 入口。本目录将共享文档交付模型映射到 Claude Code 原生规则、选定 settings/MCP 示例、提示词与独立 Skill 来源，同时维护 Claude 网页版／桌面版适用的指令与 Skills。Codex 仍保留最完整的配置示例，各平台能力并不完全相同。

本地或账户同步 Skill 的调用见 [Claude Code 提示词](examples/PROMPTS.md)。Claude 网页版／桌面版个性化设置见独立的 [Instructions for Claude（仅英文版）](../../docs/claude-personalized-instructions.md)，其账户设置与本地 `CLAUDE.md` 规则作用域不同；账户 Skills 见 [claude.ai 上传流程](#claudeai-skill-upload)。这些入口不表示所有 Claude 产品均已完成运行验收。

参考的 Claude Code 官方载体：

- memory（记忆）：`CLAUDE.md`
- settings：`.claude/settings.json`
- skills：`.claude/skills/*/SKILL.md`

官方文档：

已于 2026-09-04 重新核查；memory 页面已于 2026-10-01 针对 `AGENTS.md` 支持再次核查；以下四个页面及 [settings 参考](https://code.claude.com/docs/en/settings-reference)已于 2026-11-10（UTC）针对下文的权限、`modelSettings` 与 `AGENTS.md` 导入说明再次核查：

- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/skills

## 当前结构

```text
zh-CN/claude/
  global/CLAUDE.md.template
  project/CLAUDE.md.template       # @AGENTS.md + Claude-specific guidance
  examples/README.md
  examples/settings.example.json
  examples/settings.project.example.json
  examples/mcp.example.json
  examples/PROMPTS.md
```

共享项目核在 `zh-CN/codex/project/AGENTS.md.template`；Skills 只在 `zh-CN/skills/`。源模板不活动，安装时去掉 `.template` 后缀；按需分别选规则、settings、MCP 和 Skills，不递归复制适配目录。完整[源到目标映射](../docs/installation.md#source-and-destination-map)与[迁移说明](../docs/layout-migration.md)。

项目 settings 保留常见密钥路径 Read deny 和危险命令 ask 护栏；先匹配 `.env.*`、再以 `!.env.example` 排除示例文件，只在同一权限列表按顺序生效，不能撤销其他设置来源的 deny。在 Claude Code `2.1.321`、`2.1.322` 与 `2.1.328` 的合成探针中，Read 拒绝规则同样拒绝了对匹配路径的内置 Edit 和 Write；NotebookEdit 未被该规则拒绝，只是因为必须先 Read 而失败。官方文档没有说明这些效果及其起始版本，升级后应重新核查。规则不能阻止脚本自行读取文件，Windows 上也不应据此宣称沙箱隔离。依赖这些护栏前应使用 Claude Code `2.1.325` 或更高版本：`2.1.319` 修复了 Bash deny/ask 规则漏掉含引号命令词的问题，`2.1.321` 修复了 deny 规则漏掉 `cp` 或 `mv` 写入目录的目标文件的问题，`2.1.323` 修复了 Write 和 Edit 在某些情况下能写入 `Read` deny 规则所覆盖路径的问题，`2.1.325` 修复了 `Read(.env)` 等相对规则在 `cd` 后不再覆盖项目的问题。在 `2.1.322` 上，先切换目录的探针读出并改写了受保护的 `.env`；`2.1.328` 拒绝了这两项操作。详见[兼容性](../docs/compatibility.md)。用户 settings 示例提供 `opus`、针对 `claude-opus-5-5` 的 `high` 推理强度、未自行指定推理强度的子代理使用 `high`、attribution、用户凭据路径保护和 MCP 审批偏好；模型别名变化时需要核对对应的 `modelSettings` 键。`enableAllProjectMcpServers=false` 不能证明 headless 会话不会连接项目 MCP。[官方 settings](https://code.claude.com/docs/en/settings)、[MCP](https://code.claude.com/docs/en/mcp)

项目 MCP 示例采用 DeepWiki 与 Tavily HTTP 服务：前者用于公开仓库理解，后者用于网页搜索与正文提取。合并到项目根 `.mcp.json` 并配置认证、审查数据流和批准后，才用于项目。Claude MCP 没有 Codex 的 `enabled` 字段；需要只用一个服务时，先只合并对应条目。用户和 local MCP 定义在 `~/.claude.json`，通过 `claude mcp add --scope user` 或 `--scope local` 管理，不能复制到 settings JSON 充当服务器定义。详见[示例指南](examples/README.md)和 [MCP 路由](../docs/mcp-routing.md)。示例静态存在不证明运行连接成功。

## 安装

用户全局规则安装到 `~/.claude/CLAUDE.md`；用户 settings 示例合并到 `~/.claude/settings.json`。项目配方仅装共享核心、薄适配和 settings，不默认安装项目 Skills。

安装用户级 Claude Code memory（记忆）：

```bash
(
set -e
if [ -e ~/.claude/CLAUDE.md ] || [ -L ~/.claude/CLAUDE.md ]; then
  printf '%s\n' 'Stop: merge existing user-level Claude memory manually before installing.' >&2
  exit 1
fi
mkdir -p ~/.claude
cp zh-CN/claude/global/CLAUDE.md.template ~/.claude/CLAUDE.md
)
```

安装共享项目核心和 Claude Code 项目适配文件。目标项目已有 `AGENTS.md`（例如已按 Codex 方式安装）时保留并手动合并，不要覆盖：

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
  cp zh-CN/codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
if [ ! -s /path/to/your-project/AGENTS.md ]; then
  printf '%s\n' 'Stop: the shared AGENTS.md import target must be non-empty.' >&2
  exit 1
fi
cp zh-CN/claude/project/CLAUDE.md.template /path/to/your-project/CLAUDE.md
mkdir -p /path/to/your-project/.claude
cp zh-CN/claude/examples/settings.project.example.json /path/to/your-project/.claude/settings.json
)
```

如果目标文件已存在，请手动合并。不要盲目覆盖已有 `CLAUDE.md`、`.claude/settings.json` 或 Skills。

存在非空 `AGENTS.override.md` 时，示例会在安装适配文件前停止。应先有意识地合并这一 Codex 生效来源，再选择对应的 Claude 导入（例如 `@AGENTS.override.md`）后继续；Claude 不会自动发现 override 文件。已有但为空的 `AGENTS.md` 也必须先手动修复。

Bash 项目安装在子 shell 中运行，guard 失败不会退出父交互式 shell。Windows 用户可使用[原生 PowerShell 示例](../docs/installation.md#windows-powershell-项目安装)。

## 共享项目核心

`project/CLAUDE.md.template` 是薄适配文件：其中的 `@AGENTS.md` 行导入来自 `zh-CN/codex/project/AGENTS.md.template` 的共享项目核心，其余内容只保留 Claude Code 专有指引。项目通用行为应修改 `zh-CN/codex/project/AGENTS.md.template`，不要改适配文件。

Claude Code v2.1.277 及以上版本可直接读取 `AGENTS.md`，但默认仅限不存在 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md` 的情况；将 **Project instructions** 设为 `claude-md-and-agents-md` 时会同时加载两者。本适配包含 `CLAUDE.md`，因此只要该 `CLAUDE.md` 被加载，显式导入就会保持 `AGENTS.md` 被加载，包括更早版本和无法直接读取 `AGENTS.md` 的会话，且不会重复加载（[memory 文档](https://code.claude.com/docs/en/memory#agents-md)，2026-10-01 核查，2026-11-10 复查）。在 Windows 上应使用导入而不是软链接。可在新会话中运行 `/memory` 或 `/context` 确认两个文件均已加载。

导入只共享文本指令，不能替代 Claude Code 的 settings、permissions、hooks、Skill 发现或其他平台控制；导入内容仍会占用上下文。

<a id="claudeai-skill-upload"></a>

## claude.ai Skill 上传

当 RD Skills 需要随 Claude 账户出现在 claude.ai 对话、Cowork 和 Claude Code 中，而不是按项目安装时，使用这一路径。上传的 Skill 保存在账户中；以同一账户登录的 Claude Code 会把它们下载到 `~/.claude/skills/synced/`，名称为 `anthropic-skills:rd-*`（[Claude Code skills 文档](https://code.claude.com/docs/en/skills)，2026-10-09 核查）。claude.ai 以插件形式保存的上传会同步到 `~/.claude/plugins/synced/`，调用名为 `/rd-*:rd-*`，例如 `/rd-test:rd-test`（[插件加载文档](https://code.claude.com/docs/en/plugins/loading)，2026-12-25 核查）。文档未说明哪些上传会成为插件，请以 `/skills` 列出的全名为准。

```powershell
pwsh -File ./scripts/package-claude-ai-skills.ps1 -Language zh-CN            # 全部 16 个压缩包
pwsh -File ./scripts/package-claude-ai-skills.ps1 -Language zh-CN -Changed   # 仅与本地最近同步副本比较
```

- 脚本从所选语言的权威源 `skills/` 或 `zh-CN/skills/` 打包 15 个专业 Skill 与显式编排 Skill `rd-delivery`，输出至 `.tmp/local/claude-ai-skills/<language>/rd-*.zip`。每个被选中 Skill 一个包，顶层为 Skill 目录，打包排除仓库评测与 Codex 元数据。`manifest.json` 记录源提交和压缩包哈希。[Claude ZIP 结构要求](https://claude.com/docs/skills/how-to#package-your-skill)
- 源目录存在未提交改动时脚本拒绝打包，使每次上传都能对应到提交；试验性打包可加 `-AllowDirty`，但仍必须能够解析源提交。该参数允许未提交的内容改动，不允许无效或尚无提交的 `HEAD`。
- 输出须与两棵权威语言源和只读同步输入相互分离。脚本拒绝链接输出路径，先使旧 manifest 失效，再清理当前托管压缩包。旧 `rd-review.zip` 或 `rd-functional-test.zip` 会触发警告，文件原样保留以便回退。只使用新 `manifest.json` 列出的文件。若清理失败，解决报告的文件冲突后重新运行，再使用新的上传文件。
- `-Changed` 将运行时载荷与 Claude Code 最近同步到 `~/.claude/skills/synced/` 和 `~/.claude/plugins/synced/` 的副本比较。请以目标账户登录并启用 Skill 同步。元数据的 `name` 和 `description` 按取值比较，其余内容逐字节比较。同一 Skill 有多个同步副本时，只有全部一致才算一致。存在多个同步账户时，用 `-SyncedRoot` 指定任一目录树下的一个账户目录。所选同步根存在旧 `rd-review` 或 `rd-functional-test` 时会收到警告。账户变更须在 claude.ai 上处理。
- 打开 [claude.ai 的个人 Skills 页面](https://claude.ai/customize/skills/yours)。桌面版可进入 **Customize > Skills**，如侧栏显示 **Plugins** 则从该入口进入。选择 **Add > Upload skill**，若 **Add** 中未显示 **Upload skill**，选择 **Upload plugin**。添加 ZIP，页面如显示 **Upload** 按钮则点击完成上传。启用上传的 Skill，并确认该名称在账户中对应预定版本。[Claude 上传指引](https://claude.com/docs/skills/how-to#upload-the-skill)
- 每个环境只保留一个来源。项目 `.claude/skills/rd-*` 或个人 `~/.claude/skills/rd-*` 副本不会隐藏同步副本：两者都会加载，本地副本占用 `/rd-*`，同步副本仍可通过 `/anthropic-skills:rd-*` 使用，插件副本为 `/rd-*:rd-*`。使用上传的 Skill 时，项目规则配方保持不复制 Skills，也不另行默认安装本地 fallback 副本。

### 迁移账户中的旧名称

1. 打包前保留旧发布 ZIP 或源修订，以及账户中的自定义改动。打包当前套件并上传所需的新 Skill。文档评审用 `rd-doc-review`，差异评审用 `rd-code-review`。
2. 在目标账户的 Skill 列表中启用新名称，确认替代项可用后分别关闭旧条目（`rd-review` → `rd-doc-review`、`rd-functional-test` → `rd-test`）。保留已关闭的旧条目以便回退。以账户为同步源进行变更。[Claude Code 账户同步](https://code.claude.com/docs/en/skills#skills-synced-from-claudeai)
3. 等待 Claude Code 同步后，在 `/skills` 中确认名称；账户 Skill 列在 **claude.ai sync** 分组。用一个小文档试运行 `/anthropic-skills:rd-doc-review`，用一个小 diff 试运行 `/anthropic-skills:rd-code-review`，再用 `/anthropic-skills:rd-test` 编写一份单元测试计划。插件副本使用 `/rd-doc-review:rd-doc-review` 等对应名称。更新使用旧名称的保存提示词及账户指令。同步后用 `-Changed` 对比本地下载副本，并在 claude.ai 另行确认生效集合。明确安装过的本地副本仍按本地流程迁移。
4. 需要回退时重新启用保留的旧条目，或上传另存的旧包，只关闭本次要回退的新条目，并恢复对应的提示词和规则。同步后再次检查账户与客户端发现到的名称。本地目录按[本地迁移步骤](../docs/installation.md#migrate-from-rd-review)处理。

## 支持与验证范围

本适配提供用户/项目原生规则、选定 settings/MCP 入口和独立 Skill 来源。规则导入、载体位置和 Skill scope 已核对官方文档；当前布局的源码维护隔离只在记录的 Claude CLI fixture 中做有界验证，不能升级为全部指令、配置、MCP 或账户行为验收。静态门禁、打包比对与真实客户端结果分别报告，见[兼容性记录](../docs/compatibility.md)。

项目权限模式属于护栏；wrapper/复杂命令拦截、MCP 连接、账户远端最新状态、交互菜单和业务验收需在目标环境核验。修改 `CLAUDE.md`、settings 或 Skills 时复核相关载体与版本，不从其他产品的行为推导 Claude 结果。更换模型后，在目标会话中运行 `/doctor prompt-audit`（Claude Code v2.1.283 或更高版本）。它会报告为旧模型编写的指令、失效引用和相互矛盾之处，在你应用其建议前不会修改任何文件（[memory 文档](https://code.claude.com/docs/en/memory)，2026-12-24 核对）。

## 本地 fallback 与验证边界

账户上传适用于 Claude 桌面/聊天与登录同一账户的 Claude Code；本地项目/团队或不采用账号 Skill 的环境仍可从 `zh-CN/skills/` 安装到 `.claude/skills/` 或 `~/.claude/skills/`，见[可选安装](../docs/installation.md#optional-projectteam-and-claude-code-local-fallback)。默认调用账户全名 `/anthropic-skills:rd-*`，插件副本为 `/rd-*:rd-*`；明确采用本地 fallback 时才使用 `/rd-*`。同步缓存只作只读比较目标，不编辑、不打包为源。目录迁移没有上传账户或修改用户安装，也没有完成全部客户端验收。
