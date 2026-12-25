# Codex & Claude Kit

[![最新正式版](https://img.shields.io/github/v/release/alieismy/codex-claude-kit?label=Release&logo=github&color=2563eb)](https://github.com/alieismy/codex-claude-kit/releases/latest)
[![MIT 许可证](https://img.shields.io/github/license/alieismy/codex-claude-kit?label=License&color=15803d&logo=spdx&logoColor=white)](../LICENSE)
[![PR 校验状态](https://github.com/alieismy/codex-claude-kit/actions/workflows/validate.yml/badge.svg?event=pull_request)](https://github.com/alieismy/codex-claude-kit/actions/workflows/validate.yml)
[![16 个研发技能](https://img.shields.io/badge/RD%20Skills-16-7c3aed?logo=markdown&logoColor=white)](#skills)

[English](../README.md) · **简体中文** · [仓库能力](#inside) · [角色与场景](#skills) · [使用示例](#examples) · [快速开始](#setup)

这套工具为 Codex 和 Claude Code 提供**全局规则、项目规则、16 个研发技能（RD Skills）和配置示例**。你可以用它整理需求、设计系统、实现功能，也可以用它评审变更、验证软件行为。

各部分可以按需使用。你可以单独安装技能，让两个客户端共用项目规则，也可以保留现有配置，选一条提示词直接试用。

<a id="inside"></a>
<a id="architecture"></a>

## 仓库提供什么能力

| 组成 | 可以做什么 | 查看源文件与指南 |
|---|---|---|
| **全局规则** | 设定跨项目通用的工作习惯，包括回复语言、如何处理不确定信息、何时提问、哪些操作需要授权。 | [Codex](codex/global/AGENTS.md.template) · [Claude Code](claude/global/CLAUDE.md.template) |
| **项目规则** | 约定以哪份需求为准、如何保留已有修改、交付前必须通过哪些检查。 | [共享项目规则](codex/project/AGENTS.md.template) · [Claude 适配模板](claude/project/CLAUDE.md.template) |
| **研发技能** | 按任务选择需求分析、架构设计、界面与交互设计、开发、评审、测试、故障诊断或技术写作等工作方法。 | [按角色选技能](#skills) · [使用指南](docs/user-skills-guide.md) |
| **配置示例** | 在配置客户端前，了解模型选择、沙箱设置、工具权限和模型上下文协议（MCP）服务的连接方式。 | [Codex TOML](codex/examples/README.md) · [Claude JSON](claude/examples/README.md) · [MCP](docs/mcp-routing.md) |
| **任务提示词** | 用现成的示例说明输入材料、工作范围、预期产出和验证要求。 | [Codex 提示词](codex/examples/PROMPTS.md) · [Claude Code 提示词](claude/examples/PROMPTS.md) |

工具包的**三层结构**分别对应个人、项目和任务。全局规则表达个人偏好，项目规则记录团队约定，技能提供完成一项任务的方法。客户端配置控制工具权限，提示词说明这次要做什么。

<a id="skills"></a>
<a id="who-this-is-for"></a>
<a id="skill-reference-fifteen-specialists-and-one-explicit-orchestrator"></a>

## 适用角色与使用场景

15 个专业技能都能独立使用。一个人可以承担多种角色，按手头的问题选择即可。

| 使用者 | 典型场景 | 适用技能 |
|---|---|---|
| **系统设计师** | 为批量操作编写软件设计文档，定义接口返回值、页面状态、键盘焦点和超时后的恢复方式。 | [rd-design](skills/rd-design/SKILL.md) · [rd-ui-ux](skills/rd-ui-ux/SKILL.md) |
| **系统架构师** | 评估服务能否达到目标，对比同步处理与异步队列，说明方案取舍。 | [rd-feasibility](skills/rd-feasibility/SKILL.md) · [rd-solution](skills/rd-solution/SKILL.md) |
| **软件工程师** | 梳理现有调用链，制定兼容旧版本的开发计划，或根据产品需求实现功能并完成开发自测。 | [rd-codebase](skills/rd-codebase/SKILL.md) · [rd-dev-plan](skills/rd-dev-plan/SKILL.md) · [rd-implement](skills/rd-implement/SKILL.md) |
| **产品经理、需求分析师** | 将访谈记录整理成产品需求文档（PRD），明确优先级、待决事项与验收条件。 | [rd-requirement](skills/rd-requirement/SKILL.md) |
| **评审人员** | 检查设计文档或测试报告中的矛盾，或对照已确认的需求评审代码变更。 | [rd-doc-review](skills/rd-doc-review/SKILL.md) · [rd-code-review](skills/rd-code-review/SKILL.md) |
| **测试工程师、开发人员** | 设计回归测试，在指定构建版本上复验缺陷，或排查间歇性故障。 | [rd-test](skills/rd-test/SKILL.md) · [rd-diagnose](skills/rd-diagnose/SKILL.md) |
| **研究人员、标准编写者、技术作者** | 查阅原始资料核实技术主张，修订标准条款，或撰写决策简报。 | [rd-research](skills/rd-research/SKILL.md) · [rd-specification](skills/rd-specification/SKILL.md) · [rd-writing](skills/rd-writing/SKILL.md) |

**需要协调多个阶段？** 第 16 个技能 [rd-delivery](skills/rd-delivery/SKILL.md) 在你明确要求编排时跟踪决策、交付物、检查点与交接事项。用自然语言说明即可。仅要求多份输出不会触发编排。

<a id="examples"></a>

## 使用示例

### 在多个项目和客户端之间共用规则

假设你维护两个仓库。两个项目都要求标明哪些结论尚未验证，其中只有计费服务需要检查旧版客户端兼容性。

- 在**全局规则**中写明对证据的要求。
- 在计费服务的**项目规则**中写明兼容性要求。Codex 读取 `AGENTS.md`，配套的 Claude Code 模板安装为 `CLAUDE.md` 后通过 `@AGENTS.md` 导入同一份规则。
- 评审具体变更时，告诉客户端要检查的范围和问题。在已有代码改动且本地安装了技能的项目中，可以向 Claude Code 发出以下请求。

```text
/rd-code-review 对照 HEAD 评审工作区变更。旧版客户端还能读取新的响应吗？
请引用相关代码和测试，区分已核实的问题与待确认项。不要修改文件。
```

### 先读懂配置示例，再决定采用哪些设置

在任一客户端打开本仓库根目录。无需安装技能，就能试用下面的提示词。

```text
请阅读 zh-CN/codex/examples/config.project.example.toml 和
zh-CN/claude/examples/settings.project.example.json。
哪项配置会限制 Codex 中 Shell 命令的网络访问？哪些 Git 操作会让
Claude Code 请求确认？只解释示例，不修改设置，不执行 Git 命令。
```

[Codex 示例](codex/examples/config.project.example.toml)在工作区沙箱中设置了 `network_access = false`。[Claude 示例](claude/examples/settings.project.example.json)对匹配 `git commit`、`git push` 等规则的命令要求确认。当前会话实际生效的权限需要另行核对。

### 批量审核与重试，从需求到测试

假设操作员一次可以审核一至五条记录，**只允许重试明确失败的记录**。以下示例使用 Codex CLI 的调用方式，按当前任务选用即可。

**需求分析** · 写清楚验收条件。

```text
$rd-requirement 为一次审核一至五条记录的功能起草一份简短 PRD。
只允许重试明确失败的记录。请给出同批记录结果不一致时的验收条件，
并列出仍需产品负责人决定的问题。
```

**架构选型** · 比较两种处理耗时操作的方案。

```text
$rd-solution 每批最多审核五条记录。请比较两种做法，一种是等全部结果
返回，另一种是先返回批次 ID，稍后再查询结果。请从响应时间、超时恢复
和旧版客户端兼容性三个方面说明取舍。
```

**软件设计** · 假设团队选择了状态查询方案，明确结果未知时如何处理。

```text
$rd-design 只允许重试明确失败的记录，超时表示结果未知。
请定义每条记录的返回信息、状态查询方法和重试条件，
说明客户端丢失响应后如何恢复。只做设计。
```

**代码实现** · 在已有重试逻辑、允许修改代码的项目中使用。

```text
$rd-implement 按已确认的 PRD 修改现有重试逻辑，只提交明确失败的记录。
保持公开接口不变，补充同批记录结果不一致时的回归测试。
报告实际执行的检查和结果，不要提交 Git 变更。
```

**软件测试** · 这条示例给出了完整的输入，可以直接试用，无需修改文件。

```text
$rd-test 只设计一个测试用例。A 已成功，B 已失败，C 超时且结果未知。
只允许重试明确失败的记录。重试请求应包含哪些记录 ID？
给出预期结果和用例执行状态，不要运行测试。
```

**预期结果** · 重试请求只包含 `B`，用例状态为**未运行**。C 超时后，处理结果仍然未知。要确认实际使用了哪个技能，请查看客户端的调用记录。

[完整案例](docs/rd-engineering.md#贯穿示例) · [实现与评审提示词](docs/user-skills-guide.md#rd) · [提示词索引](PROMPTS.md)

<a id="setup"></a>

## 快速开始

仓库根目录的[英文版](../README.md)是维护基线。`zh-CN/` 提供对应的中文规则、技能、配置示例和指南。两个客户端共用同一套技能源文件。

### 获取仓库

本地安装可以下载并解压[最新发布版](https://github.com/alieismy/codex-claude-kit/releases/latest)，也可以克隆默认分支。**要为 Claude 账户打包上传技能，请用 Git 克隆仓库。** 打包脚本需要读取提交号，源码 ZIP 中没有这项信息。

```sh
git clone https://github.com/alieismy/codex-claude-kit.git
cd codex-claude-kit
```

### 选择规则与配置

- **规则** · 个人规则放在 `$CODEX_HOME/AGENTS.md`（默认 `~/.codex/AGENTS.md`）或 `~/.claude/CLAUDE.md`。安装项目规则时，按[源文件与安装位置对照表](docs/installation.md#source-and-destination-map)去掉 `.template` 后缀。已有文件请先备份再合并。若存在生效的 `AGENTS.override.md`，先[核对覆盖规则与 Claude 的导入目标](claude/README.md#安装)。
- **客户端配置** · [Codex 用户配置示例](docs/codex-configuration-guidance.md)采用 `workspace-write`，启用实时搜索和记忆，并显式按名称过滤从 Shell 继承的环境变量。高权限配置单独提供。用户示例中的外部 MCP 服务默认关闭。在任一客户端启用工具前，请核对权限和[环境变量](docs/installation.md#environment-variables)。

本仓库根目录的 `AGENTS.md` 和 `.claude/settings.json` 仅用于维护本仓库。为自己的项目配置规则时，请使用上面链接的模板。

### 安装与验证技能

请在**仓库根目录**打开 **PowerShell 7**，执行下方对应客户端的命令。使用 Bash 或仅为某个项目安装时，见[安装指南](docs/installation.md#skills)。

> **从旧版升级？** 请先检查本地修改。安装器会先将已有副本备份到 `~/.agents/backups/`，再替换它管理的 16 个技能。同一目标目录只选一种语言。旧名称的目录会保留。按[迁移指南](docs/installation.md#migrate-from-rd-review)将 `rd-review` 改为 `rd-doc-review`，将预览版的 `rd-functional-test` 改为 `rd-test`。

**Codex** · 安装到当前用户的 `~/.agents/skills/`。

```powershell
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -CheckOnly
```

**Claude Code** · 以下命令安装到本机的 `~/.claude/skills/`。使用账户同步时，请直接按 [claude.ai 上传指南](claude/README.md#claudeai-skill-upload)操作，避免重复安装。

```powershell
$dest = Join-Path $HOME '.claude/skills'
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -DestinationRoot $dest
pwsh -File ./scripts/install-rd-skills.ps1 -Language zh-CN -DestinationRoot $dest -CheckOnly
```

`-CheckOnly` 用于比对安装文件和所选语言的源文件。要确认客户端已发现技能，请新开会话，在 `/skills` 中查找 `rd-test`。

| 客户端 | 调用上方测试示例时使用的开头 |
|---|---|
| Codex CLI | `$rd-test` |
| Claude Code 本地技能 | `/rd-test` |
| Claude Code 账户同步技能 | `/anthropic-skills:rd-test` |
| Claude Code 账户插件 | `/rd-test:rd-test` |

[同时使用两个客户端的团队](docs/installation.md#mixed-client-teams)可以共享项目规则。项目级技能在 Codex 中放入 `.agents/skills/`，在 Claude Code 中放入 `.claude/skills/`。如遇技能缺失或重复，见[排查指南](docs/user-skills-guide.md#trouble)。

### 网页版与桌面版

Claude 网页版和桌面版请参阅[账户指令（英文）](../docs/claude-personalized-instructions.md)与[技能上传指南](claude/README.md#claudeai-skill-upload)。ChatGPT 网页版有独立的[自定义指令指南](docs/personalized-custom-instructions.md)。账户指令不会授予本地工具权限。部署、发布和账户变更需要单独授权。

## 验证

以下命令供贡献者在仓库根目录运行，需要 PowerShell 7 和隔离环境中的 Python 3.9 或更高版本。

```powershell
python -m pip install -r requirements-validation.txt
pwsh ./scripts/validate.ps1
pwsh ./scripts/test-validator.ps1
git diff --check
```

<details>
<summary>安装、打包、离线试验和发布检查</summary>

修改安装器、打包脚本或 [Jev 试验](docs/jev-pilot.md)时，运行相关的隔离测试。

```powershell
python scripts/test-skill-installation.py
python scripts/test-skill-packaging.py
python scripts/test-jev-pilot.py
```

仅在本地试打包尚未提交的技能变更时使用 `--allow-dirty`。发布前运行 `pwsh ./scripts/validate-release.ps1`，核对官方 Codex Schema，并用匹配版本的 CLI 严格加载配置示例。详见[发布检查清单](docs/release-checklist.md)。

</details>

仓库校验覆盖文件结构与内容约定。客户端实际验证过的场景见[兼容性与实测记录](docs/compatibility.md)。

## 帮助与项目信息

- [用户级技能指南](docs/user-skills-guide.md) · [设计取舍](docs/rd-skills-assessment.md) · [目录迁移与 Cursor 支持退役说明](docs/layout-migration.md)
- [反馈问题](https://github.com/alieismy/codex-claude-kit/issues) · [贡献指南](../CONTRIBUTING.md) · [安全问题报告](../SECURITY.md) · [版本记录](../CHANGELOG.md)

本项目独立维护，采用 [MIT 许可证](../LICENSE)，与 OpenAI、Anthropic 无隶属关系。参考项目与第三方声明见[来源与致谢](../ATTRIBUTION.md)。感谢 [LINUX DO](https://linux.do/) 社区的讨论与反馈。
