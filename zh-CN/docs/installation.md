# 安装说明

codex-claude-kit 提供配置、规则、指令、提示词与 Skills 模板，以 Codex 和 Claude Code 为主要入口，同时覆盖 Claude 网页版／桌面版适用的指令与 Skills，以及 ChatGPT 网页版专用指令。请审阅并合并到目标作用域，不要盲目覆盖已有文件。

<a id="source-and-destination-map"></a>

## 源与安装目标映射

规则、settings/MCP 和 Skills 分别选择。源模板不活动；安装时去掉 `.template` 后缀，已有目标先做可验证备份再合并。中文通常使用下表源路径前加 `zh-CN/`；Claude 账户指令指南直接使用所链接的共用英文版文档（无中文版指令正文）。不要递归复制源适配目录，也不要把账号同步缓存作为源。

| 载体 | 源 | 原生安装目标 |
|---|---|---|
| 共享项目规则 | `codex/project/AGENTS.md.template` | `{project}/AGENTS.md` |
| Codex 全局规则 | `codex/global/AGENTS.md.template` | `{CODEX_HOME}/AGENTS.md` （默认 `~/.codex`） |
| Codex 用户配置 | `codex/examples/config.example.toml` | `{CODEX_HOME}/config.toml` |
| Codex 项目配置 | `codex/examples/config.project.example.toml` | `{project}/.codex/config.toml` （受信任项目） |
| Claude 全局/项目规则 | `claude/{global,project}/CLAUDE.md.template` | `~/.claude/CLAUDE.md`; `{project}/CLAUDE.md` |
| Claude 用户/项目 settings | `claude/examples/{settings,settings.project}.example.json` | `~/.claude/settings.json`; `{project}/.claude/settings.json` |
| Claude 项目 MCP | `claude/examples/mcp.example.json` | `{project}/.mcp.json` |
| Claude Code 提示词 | `claude/examples/PROMPTS.md` | 选用任务启动提示词；不是常驻规则 |
| Claude 账户指令 | [Claude 账户指令指南](../../docs/claude-personalized-instructions.md) | Claude 网页版／桌面版账户自定义指令 |
| ChatGPT 网页版专用指令 | `docs/personalized-custom-instructions.md` | ChatGPT 网页版自定义指令 |
| 本地共享 Skills | `skills/rd-*` | 所选用户/项目 Skill 根 |
| Claude 账号 Skills | `skills/rd-*`, 通过上传打包脚本 | claude.ai Customize → Skills；Code 接收账号同步 |

Claude 用户/local MCP 在 `~/.claude.json`，用 `claude mcp add --scope user` 或 `--scope local` 管理，不是 settings JSON 中的服务器定义。settings 与 MCP 的作用域和存储位置须分别选择，见 [Claude 适配说明](../claude/README.md)。源目录迁移不会更新个人安装，见[布局迁移](layout-migration.md)。

## Codex 规则

安装全局规则：

```bash
codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$codex_home"
if [ ! -s "$codex_home/AGENTS.override.md" ] && [ ! -e "$codex_home/AGENTS.md" ]; then
  cp zh-CN/codex/global/AGENTS.md.template "$codex_home/AGENTS.md"
fi
```

安装项目规则：

```bash
if [ ! -s /path/to/your-project/AGENTS.override.md ] && [ ! -e /path/to/your-project/AGENTS.md ]; then
  cp zh-CN/codex/project/AGENTS.md.template /path/to/your-project/AGENTS.md
fi
```

如同一层级存在非空 `AGENTS.override.md`，它是当前生效的指令来源；应先创建独立备份并有意识地合并，不要创建不会生效的 `AGENTS.md`。如已有 `AGENTS.md`，也应先备份，再只合并需要的章节，并保留现有个人或项目特定约束；不得直接替换个人全局文件。模板包含角色、语言、推理深度、授权和交付纪律等观点化默认值，应按实际用户、团队与仓库调整；`zh-CN/` 全局模板有意默认使用简体中文。

Codex 加载全局和适用的项目 `AGENTS.md` 规则链，这一过程不依赖是否选中 Skill。因此，全局 v7.8 模板把真实性纪律、响应模式、价值优先执行、上下文健康、执行效率与上下文卫生、输出前审核、输出规则、证据状态边界、“无需修改”合法性、有边界的实现纪律、既有行为与指令面保护、验证失败归因和精简的 RD 交付基线作为常驻能力：未触发 RD Skill 时仍然生效；触发匹配 Skill 后，只叠加完整专业工作流；上述控制规则仍由全局模板常驻提供，不以 Skill 作为唯一来源。

Codex 在每次运行开始时发现一次指令链。同一层级存在非空 `AGENTS.override.md` 时，它优先于 `AGENTS.md`；全局规则先加载，项目规则再从仓库根目录向当前工作目录依次加载，因此更靠近当前目录的规则优先级更高。合并内容达到 `project_doc_max_bytes` 后停止加载；修改指令文件后，需要新建运行或会话才会生效。详见 OpenAI 官方文档 [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。

共享项目模板覆盖工程与文档交付，区分设计与实现、任务验收与长期质量门禁。RD 套件为文档与软件变更提供专业流程。Skills 单独安装，项目已有的可执行检查继续适用。

### 验证指令加载

在仓库根目录启动一次新的非交互运行，让它报告已加载的全局和项目指令来源：

```text
codex --sandbox read-only --ask-for-approval never exec "Summarize the current instructions and list their source files in precedence order."
```

需要验证更靠近工作目录的 `AGENTS.md` 或 `AGENTS.override.md` 时，再从嵌套目录运行：

```text
codex --cd path/to/nested-directory --sandbox read-only --ask-for-approval never exec "List the instruction sources you loaded in precedence order, then summarize the effective guidance."
```

`--sandbox read-only` 请求只读策略，`--ask-for-approval never` 禁用审批提示。请确认沙箱能够执行该策略，尤其是在[原生 Windows](codex-configuration-guidance.md#可选的-windows-mxc-偏好) 上。

设置 `CODEX_HOME` 后，Codex 从该目录读取全局指令；未设置时默认使用 `~/.codex`。指令文件修改后应再次新建运行，因为指令链只在每次运行或 TUI 会话启动时构建一次。这些检查只能证明该次运行报告了哪些来源以及如何概括其内容，不能保证以后必然遵守，也不构成运行验收或业务验收。详见 OpenAI 官方的 [`codex exec` 说明](https://learn.chatgpt.com/docs/developer-commands#codex-exec)和[只读非交互安全组合](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations)。

## Skills

### 按交付物逐步采用

从当前交付物的责任 Skill 开始。套件包括 15 个专业 Skill 和 1 个编排 Skill `rd-delivery`，后者仅用于明确要求多阶段或多文档协调的任务。单一交付物可直接使用对应的专业 Skill。PRD 用 `rd-requirement`，软件契约用 `rd-design`，界面与交互设计用 `rd-ui-ux`，代码实现与开发验证用 `rd-implement`，软件测试设计与验收证据用 `rd-test`。文档独立评审用 `rd-doc-review`，代码差异独立评审用 `rd-code-review`。

既有项目应保留控制性文档、术语、批准记录和工作惯例。先在一个范围明确的真实任务上使用合适的专业 Skill，检查输出与证据边界，再按实际收益扩大采用。研究和评审在任务确实需要时是合适入口，不是所有文档的强制前置阶段。

下方 PowerShell 安装器按整套管理声明的 16 个 `rd-*` 目录。可先采用其中少数能力。组合多个客户端前，为每个客户端选择来源与作用域，并按下方平台说明检查实际发现结果。

已有明确的用户级安装时优先复用。项目/团队安装和 Claude Code 本地 fallback 属于单独选择。旧套件升级见[旧名称迁移](#migrate-from-rd-review)。Claude 桌面/聊天和 Claude Code 的账户共享见 [claude.ai 上传](../claude/README.md#claudeai-skill-upload)。

### Skill 来源与作用域

英文 `skills/` 是仓库的 canonical Skill 源；`zh-CN/skills/` 是对应的简体中文翻译包。`~/.agents/skills/`（或 `$HOME/.agents/skills/`）下的用户级副本是已安装的个人副本，不是第二个仓库源。应为每个项目在明确的作用域选择一个明确来源安装。若多个用户级或项目级发现目录中存在同名 Skill，Codex 不会合并这些目录；选择和优先级可能产生歧义，因此应先检查发现到的副本，只有在获得明确授权后才移除或迁移无意中的重复副本。

安装前记录语言、源修订、目标作用域和当前 Skill 集合。先检查已有目标，再决定是否替换。安装器备份其管理的目录。套件之外的个人 Skills 继续使用各自的来源和更新流程。

使用 Bash 首次安装到用户级目录。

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

在 PowerShell 中，推荐使用带完整校验的用户级安装脚本：

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -CheckOnly
```

该脚本只管理声明的 16 个 `rd-*` 目录。它先在 `$HOME/.agents/backups` 下建立并校验 SHA-256 备份，再暂存、校验待安装文件，最后逐文件比对安装树与暂存的源快照。安装时，目标、实际生成的备份目录和两棵权威语言源须相互分离。只要生成的备份目录相互分离，`-BackupRoot` 可以是它们的共同父目录。脚本拒绝链接路径和含链接的文件树，并通过文件锁阻止同一目标并发操作。`-CheckOnly` 只执行最终比对，不写入文件，允许与权威源只读比较，存在未解决的操作时会停止。安装和 `-CheckOnly` 遇到目标内的旧 `rd-review` 或 `rd-functional-test` 目录会提示警告，并保留原目录。

替换前，安装器持久化原文件哈希、原先不存在的目录、替换文件哈希及备份／暂存位置。它先把完整目标目录移入同卷暂存区，再移入替换目录，递归清理放在完成后。普通异常会尝试恢复并校验原状态；进程被终止后，目标中的操作记录会保留，后续安装会停止，不会把半完成目录作为新基线。使用显式恢复入口：

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -DestinationRoot 'path/to/your-project/.agents/skills' -Recover
```

传入中断安装使用的同一目标。恢复从持久化记录读取备份位置，无需原来的 `-Language` 和 `-BackupRoot`。兼容九项旧版和十三项预览版安装器留下的待恢复记录。改动目标前先校验备份，若目标后来被编辑且与两份记录均不一致，则拒绝覆盖。若安装已经校验并标记完成，恢复只完成该操作的收尾。恢复完成后重复执行无副作用。恢复成功前保留操作记录、备份和暂存树。退出后可能保留小型锁文件，仅凭文件存在无法判断锁仍被占用。替换前关闭可能读取或编辑这些 Skills 的客户端，因为整套目录切换对其他读取者不是原子操作。Windows 进程中断测试不证明断电持久性或网络文件系统保证。

使用 Bash 首次安装到项目级目录。

```bash
(
skill_target="/path/to/your-project/.agents/skills"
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

<a id="optional-projectteam-and-claude-code-local-fallback"></a>

### 可选项目/团队与 Claude Code 本地 fallback

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -DestinationRoot 'path/to/your-project/.agents/skills'
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -DestinationRoot 'path/to/your-project/.agents/skills' -CheckOnly
# Claude Code local fallback: choose instead of account Skills where required
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -DestinationRoot 'path/to/your-project/.claude/skills'
```

源始终是对应语言的共享 Skills 树。选择项目/团队安装时明确谁负责更新与验收；Claude Code 官方支持 `.claude/skills`，不能把 `.agents/skills` 宣称为 Codex 与 Claude Code 通用发现根。用户级 fallback 可将目标设为 `$HOME/.claude/skills`。先盘点同名来源，已有用户/account 副本时不默认追加；仅在授权范围内替换。

<a id="migrate-from-rd-review"></a>

### 迁移旧版评审与测试名称

从九项套件升级时，文档评审从 `rd-review` 迁至 `rd-doc-review`，代码评审使用 `rd-code-review`。从十三项预览版升级时，将 `rd-functional-test` 替换为 `rd-test`，原功能验收仍在范围内。新套件还提供 `rd-codebase`、`rd-dev-plan`、`rd-diagnose`。以下操作仅针对实际存在的旧名称和本地安装。

1. 记录原来源修订、语言及发现根目录。关闭可能读写 Skills 的客户端。如有未完成安装，先以其原目标运行 `-Recover`，之后再移动或替换该操作记录涉及的文件。
2. 备份实际存在的各旧版 Skill 和引用它的个人或项目规则、提示词。将备份放到各 Skill 发现根之外，并验证备份与当前安装一致。如有旧来源修订，再比对旧 Skill 与该修订，识别本地改动并判断哪些内容应保留到替代流程。新安装器的托管备份不包含两个旧名称。
3. 按所选语言和目标执行安装，再用相同参数加 `-CheckOnly`。保留安装器报告的备份位置用于回退。确认新安装树后，将每个旧名称的目录移到所有 Skill 发现根之外归档。只在同一发现根内改名仍可能被发现。更新生效中的规则、提示词和个人 Skill 引用，按用途指向 `rd-doc-review`、`rd-code-review` 或测试用的 `rd-test`。历史引用保留为证据。
4. 在目标项目启动新会话，使用 `/skills` 或 Skill 选择器确认使用预定的新副本，旧本地名称不再出现。用一个小文档试运行 Codex 的 `$rd-doc-review` 或本地 Claude Code 的 `/rd-doc-review`，然后以对应语法在一个小 diff 上试运行 `rd-code-review`。迁移测试时，单独请求测试方案，确认没有声称已执行。`-CheckOnly` 确认安装文件，新会话确认发现结果，试用提示词检查选定行为。
5. 已完成安装如需回退，先关闭客户端并检查安装后新增的编辑。备份中的 `operation.json` 以 `originals` 列出安装前存在的目录，先将 `replacements` 列出的当前目录连同本地编辑移到所有发现根之外归档，再从已校验的备份完整恢复 `originals` 各目录，避免合并复制残留新版文件。如回退到旧套件，再恢复归档的旧目录及原有规则、提示词。与记录中的安装前文件比对，并在新会话复核。仅在有待恢复操作时使用 `-Recover`。

Claude 账户同步副本按[上传与迁移步骤](../claude/README.md#claudeai-skill-upload)在账户的 Skill 设置中处理。

<a id="mixed-client-teams"></a>

### 混合客户端团队

Codex 与 Claude Code 没有共同的已文档化项目 Skill 发现根。Codex 读取仓库内 `.agents/skills` 和 `$HOME/.agents/skills`；Claude Code 文档列出 `.claude/skills` 和账号同步 Skills，未列出 `.agents/skills`。每个项目选择一种安排，并记录语言和源修订：

| 安排 | 覆盖 | 代价 |
|---|---|---|
| 项目 `.agents/skills`；Claude Code 使用账号 Skills | Codex 使用随仓库版本管理的副本；Claude Code 使用账号上传 | Claude Skill 版本取决于各成员的账号上传，不随仓库修订 |
| 项目 `.agents/skills` 与 `.claude/skills` 来自同一源修订 | Codex 与 Claude Code 各自读取原生项目副本 | 两份副本须一起更新和核对 |
| 仅项目 `.claude/skills` | Claude Code 使用项目副本 | Codex 文档列出的根不含 `.claude/skills`，Codex 成员需另做用户级安装 |

第一种安排与 Claude 适配优先使用账号 Skills 的约定一致，且只保留一份项目副本。每份本地副本用安装脚本更新，并用 `-CheckOnly` 确认。加入个人 `~/.claude/skills` fallback 前应盘点同名账号／用户／项目来源。原生发现根和账号同步契约分别适用；静态安装不能证明实际选中来源。[Codex Skills](https://learn.chatgpt.com/docs/build-skills)、[Claude Code Skills](https://code.claude.com/docs/en/skills)（2026-10-12 核对）

## Codex 配置

### 项目配置示例

仅在受信任项目需要写入工作区时使用 `zh-CN/codex/examples/config.project.example.toml`。合并到 `.codex/config.toml` 后，用户的 `read-only` 沙箱和审批策略可能被覆盖为 `workspace-write` 和 `on-request`。示例禁用该沙箱内的 shell 命令联网。若要保留更严格的设置或命名权限配置，请跳过这些覆盖项。信任项目不授予安装或部署权限。

### 用户配置示例

用户示例也请求 `workspace-write`，将符合条件的审批请求交给用户。若依赖只读限制或命名权限配置，请在采用任何示例前[核对权限设置](codex-configuration-guidance.md#指令与权限边界)。以下命令仅在用户配置文件不存在时安装标准配置。

```bash
codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$codex_home"
if [ ! -e "$codex_home/config.toml" ]; then
  cp zh-CN/codex/examples/config.example.toml "$codex_home/config.toml"
fi
```

如果 `$CODEX_HOME/config.toml` 已存在（默认路径为 `~/.codex/config.toml`），先检查实际内容，再只合并需要的片段；不得盲目覆盖正常工作的个人配置。

标准示例推荐主代理使用 `gpt-6.3-astra` 和 `xhigh` 推理强度，Plan 模式使用 `high`。子代理默认采用 `gpt-6.2-sol` 和 `high`，最多同时打开两个子线程。使用前请确认账号的模型访问权限。[示例指南](../codex/examples/README.md)说明了模型继承机制，以及基础配置、项目覆盖和可选 profile 的适用场景。

请按工作区要求评估 `web_search = "live"`、`features.memories` 和 shell 环境继承策略。示例从完整的父进程环境开始，显式设置 `ignore_default_excludes = false`，过滤名称中含 `KEY`、`SECRET` 或 `TOKEN` 的环境变量。其他名称的变量携带的凭据仍可能传给 shell 命令。

高权限配置档需要显式选择：

```text
zh-CN/codex/examples/config.full-access.example.toml
```

将该覆盖片段安装为 `$CODEX_HOME/full-access.config.toml` 后，用 `codex --profile full-access` 显式选择；它依赖已审阅的基础配置，项目配置和 CLI 参数仍可能覆盖它。完整步骤见[示例指南](../codex/examples/README.md)。不要在不可信仓库中使用 `full access`（完全访问权限）。

<a id="environment-variables"></a>

## 环境变量与 MCP 认证

先选择 [DeepWiki／Tavily 与可选服务](mcp-routing.md)。DeepWiki 的公共端点无需认证；Tavily 采用官方 OAuth 或环境变量引用的 Authorization header。用户／项目 settings、MCP 定义和进程环境属于不同配置载体，分别审阅和合并。

`.env.example` 是变量清单。可复制为不提交的 `.env`，供明确支持 dotenv 的工具读取，但复制、填写并不证明 Codex、Claude Code 或任意 MCP 会自动加载它。Tavily 本地 npm 服务的[当前入口](https://github.com/tavily-ai/tavily-mcp/blob/main/src/index.ts)调用 `dotenv.config()`，其工作目录与实际版本仍需核实；这一行为不能推广到远程 HTTP MCP 或所有客户端。远程 Tavily 示例从**客户端进程环境**读取 `TAVILY_API_KEY`，无需本地 npm 服务。

使用获准的凭据管理器或操作系统私密输入机制，将变量提供给启动 Codex／Claude Code 的进程；不要把真实 key 写进共享 JSON、TOML、URL 或命令历史。只检查变量是否存在，例如：

```powershell
if ([string]::IsNullOrWhiteSpace($env:TAVILY_API_KEY)) {
    throw 'TAVILY_API_KEY is not available to this process.'
}
```

此检查不回显值，只验证当前 PowerShell 进程；不能证明已经运行的桌面客户端或服务收到变量。持久化环境变量变更后，应重新启动受影响的 shell 和客户端；桌面应用从自身父进程继承环境，终端中的变量不自动注入已有应用。选择 OAuth 时按官方客户端流程认证，无需用 API key 替代 OAuth。

完成凭据和数据流审查后，Codex 只对选定 MCP 将 `enabled` 改为 `true`；Claude 只合并选定 `mcpServers` 条目并按原生流程批准。先检查服务／工具列表，再运行一次有边界的只读调用；分别报告解析、认证、连接和实际工具调用结果。服务列表不能证明 Tavily 认证有效，环境变量存在也不能证明连接成功。详见[Codex 示例](../codex/examples/README.md)、[Claude 示例](../claude/examples/README.md)及 [Tavily 官方说明](https://docs.tavily.com/documentation/mcp)。

英文根目录仍是权威基线；`zh-CN/` 是简体中文翻译包。目标文件已存在时，应手动合并，避免覆盖本地项目规则。

## Claude Code 适配包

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

安装项目级 Claude Code 规则和 settings，不复制 Skills。项目级 `CLAUDE.md` 是通过 `@AGENTS.md` 导入共享项目核心的薄适配文件；目标项目已有 `AGENTS.md`（例如已按 Codex 方式安装）时保留并手动合并，不要覆盖：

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

存在非空 `AGENTS.override.md` 时，示例会在安装适配文件前停止。应先有意识地合并这一 Codex 生效来源，再选择对应的 Claude 导入（例如 `@AGENTS.override.md`）后继续；Claude 不会自动发现 override 文件。已有但为空的 `AGENTS.md` 也必须先手动修复。

如果目标项目已有 `CLAUDE.md` 或 `.claude/`，请手动合并。默认情况下，Claude Code v2.1.277 及以上版本仅在工作目录及其上级目录均不存在 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md` 时直接读取 `AGENTS.md`；若 **Project instructions** 设为 `claude-md-and-agents-md`，Claude Code 会逐目录同时加载 `CLAUDE.md` 与 `AGENTS.md`，合并时应一并审查目标中的其他 `AGENTS.md`。显式导入同样适用于更早版本和无法直接读取 `AGENTS.md` 的会话，且不会重复加载 `AGENTS.md`。可在新会话中运行 `/memory` 或 `/context`，确认两个文件均已加载。

Codex 与 Claude Code 的项目规则只有一个共享源：项目通用行为修改 `zh-CN/codex/project/AGENTS.md.template`，只有 Claude Code 专有指引才修改 `zh-CN/claude/project/CLAUDE.md.template`。用户 settings 可从 `zh-CN/claude/examples/settings.example.json` 合并到 `~/.claude/settings.json`；项目 MCP 可从 `zh-CN/claude/examples/mcp.example.json` 合并到项目根 `.mcp.json`。规则安装不会自动启用这两项。用户/local MCP 应通过 CLI 管理 `~/.claude.json`；`enableAllProjectMcpServers=false` 不能证明 headless 会话连接被阻止。

### Windows PowerShell 项目安装

在本仓库根目录运行，目标项目目录应已存在。该示例仅安装项目层，保留已有共享核心，并在覆盖已有 Claude 文件前停止。替换目标占位路径；已有文件应手动合并。`throw` 会停止安装块，但保留交互式 PowerShell 会话。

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
        Copy-Item -LiteralPath 'zh-CN/codex/project/AGENTS.md.template' -Destination $core -ErrorAction Stop
    }
    if (-not (Test-Path -LiteralPath $core) -or (Get-Item -LiteralPath $core).Length -eq 0) {
        throw 'Stop: the shared AGENTS.md import target must be non-empty.'
    }
    Copy-Item -LiteralPath 'zh-CN/claude/project/CLAUDE.md.template' -Destination (Join-Path $target 'CLAUDE.md') -ErrorAction Stop
    New-Item -ItemType Directory -Path (Join-Path $target '.claude') -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath 'zh-CN/claude/examples/settings.project.example.json' -Destination (Join-Path $target '.claude/settings.json') -ErrorAction Stop
}
```

Bash 项目安装示例使用子 shell，因此 guard 中的 `exit 1` 只停止安装块，不退出父交互式 shell；这些命令仍需 Bash，例如 Windows 上的 Git Bash。上面的 PowerShell 示例使用原生命令。安装后检查非空共享核心、`@AGENTS.md` 导入和 settings；Skills 按所选来源/作用域单独验收。回退时先检查后续编辑，仅移除本次新建的文件；主动合并的文件应从安装前备份恢复。
