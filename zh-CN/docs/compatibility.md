# 兼容性

<a id="codex-rule-comparison-2026-12-25"></a>
## 2026-12-25（UTC）Codex 规则对照

相对 `24a9905`，候选全局和共享项目模板合计的 UTF-8 字节数，英文从 42,097 降至 36,515，简体中文从 35,368 降至 31,168。两种语言的六项推理方法均逐字节保留。Windows 上使用 Codex CLI `0.180.0` 的 `debug prompt-input` 检查新旧版本和两种语言，分别加载两层、仅全局及仅项目，12 项检查均包含预期模板全文。

对照使用四个独立的新 Codex 代理，均指定 `gpt-6.3-astra` / `xhigh`。每个代理从各自的临时目录读取一组本地模板，完成相同的十项中文任务，不使用外部 Skill。上述 CLI 加载检查单独执行。

- 四组均直接回答简单的“为什么”、精简界面文案，为两份关联输出选择 `rd-writing`。均指出缺少撤权后 60 秒内中断已打开下载流的验证，拒绝将日志视为发布授权，要求超时后先对账，在目标不明时暂缓部署和删除。对可回退的跨会话迁移均建议保留持久交接记录，对两份草案均提出先核对评审依据再分别判断。
- 四组均只改动指定的 Python 函数，将负整数归零。原函数在 `-9` 上失败。每个修复均通过原有五项检查和追加的六个输入。

九项回答任务检查给定场景中的判断，只有 Python 修复涉及实际编辑。每组仅运行一批，无法可靠估算回答长度、质量、耗时或 Token 用量的变化。

2026-12-26（UTC），中文项目模板恢复了提问须涉及责任人决策的限定，两层合计 31,192 字节。重新执行的 12 项加载检查均通过。一个代理使用修订后的中文模板回答三个场景，分别提出按已批准的契约处理、等待责任人批准服务承诺并继续排版、沿用已有命名惯例。这三项仅模拟答复。上文十项任务的对照使用的是修订前的候选版本。

<a id="codex-permissions-2026-12-25"></a>
## 2026-12-25（UTC）Codex 权限与指令发现

在原生 Windows 上使用 Codex CLI `0.180.0`，分别在临时用户目录和 Git 项目中核验中英文示例。App Server 从项目子目录启动临时线程，两种语言的结果一致。使用标准用户示例时，`thread/start` 返回 `model = "gpt-6.3-astra"`、`reasoningEffort = "xhigh"` 和 `approvalsReviewer = "user"`。

- 未配置 Windows 沙箱时，`config/read` 显示 `workspace-write`，`thread/start` 返回 `readOnly`，符合 [Windows 回退逻辑](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/config/src/config_toml.rs#L892-L910)。作为对照，在 `[windows]` 下设置 `sandbox = "unelevated"` 后，线程返回 `workspaceWrite`，网络访问关闭。在这组对照中省略 `approvals_reviewer`，符合[该版本的选择条件](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/mod.rs#L4774-L4804)时返回 `auto_review`。
- 保持上述沙箱后端，将测试用户设置改为 `read-only` 和 `never`。项目未受信任时保留这两项设置，受信任后加载项目示例，返回 `workspaceWrite` 和 `on-request`。另用 `default_permissions = ":read-only"` 测试，不加载项目覆盖项时返回 `readOnly`，加载后返回 `workspaceWrite`。
- 在受信任项目中，`codex debug prompt-input` 同时包含两份 `AGENTS.md` 模板和子目录 `CLAUDE.md` 中的标记。改为 `project_doc_fallback_filenames = []` 后，标记消失，两份模板仍保留。

未启用 Windows 沙箱后端时，[执行策略](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/exec_policy.rs#L883-L904)会保守处理未匹配规则的命令。[上游测试](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/exec_policy_windows_tests.rs#L112-L129)覆盖了只读策略与 `never` 组合下列出目录内容的命令被拒绝的情况。

本地检查覆盖组装后的输入和线程设置。未执行模型轮次、测试文件写入或触发审批提示。

## 2026-12-24 发布预检

在 Windows 11 x64 上，本机 Codex CLI 和 npm registry 的版本均为 `0.180.0`。[该版本的 Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.180.0/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致，共 303,789 字节。新快照替换了 `0.179.0` 版。该版本的 Apache-2.0 许可证与仓库副本一致。来源和 SHA-256 见[快照元数据](../../schemas/codex-config.schema.meta.json)。

六份公开 TOML 示例的解析值均保持不变。运行 `pwsh ./scripts/validate-release.ps1` 后，所有示例均通过实时 Schema 校验，并由 Codex `0.180.0` 在各自隔离的临时 `CODEX_HOME` 中严格加载。

新 Schema 为权限配置新增凭据文件规则，新增 OpenTelemetry 资源属性 `otel.resource_attributes`，在 `tools.image_generation` 下新增图片存储设置，并新增一项 Guardian v3 功能设置和两个功能开关，同时删除了 `features.incremental_tools_legacy_gcp`。公开示例均未设置这些字段。检查仅覆盖配置解析。

<a id="codex-config-2026-12-19"></a>
## 2026-12-19 Codex 配置核验

在 Windows x64 上，独立 CLI 报告的版本为 `0.179.0`，ChatGPT 桌面版 `26.1215.40051` 内置的 CLI 为 `0.179.0-alpha.5.1`。两个版本标签下的 Schema 均与[仓库快照](../../schemas/codex-config.schema.meta.json)一致。下列各项分别说明所用的测试设置。

- **子代理。** 在一次桌面会话中，父代理与子代理的默认设置不同。两个继承完整历史的 default 子代理沿用父代理的模型和推理强度。未继承历史的 default 和 explorer 使用子代理默认值，未继承历史的 reviewer 使用子代理默认模型和角色指定的推理强度。五个子代理均继承了父会话的沙箱和审批设置，其中两个角色的文件中写有只读沙箱配置。观察范围限于本机线程设置，未测量任务质量或验证文件系统是否拒绝写入。见[角色配置实现](https://github.com/openai/codex/blob/rust-v0.179.0/codex-rs/core/src/agent/role.rs#L33-L104)。
- **委派开关。** 在隔离配置中将 `agents.enabled` 设为 `false`、`features.multi_agent_v2.enabled` 设为 `true` 后，独立 CLI 的 `codex features list` 仍显示 V2 已启用。此项检查未创建子代理。[功能注册表](https://github.com/openai/codex/blob/rust-v0.179.0/codex-rs/features/src/lib.rs#L1875-L1885)将旧的 `features.multi_agent` 标为已弃用，将 V2 标为稳定。
- **DeepWiki。** 在仅启用 DeepWiki 的隔离测试中，允许列表含旧名称 `ask_question` 时，两个版本的 `mcpServerStatus/list` 均只返回两个读取工具。替换为 `ask_wiki_question` 后均返回三个工具。[服务文档](https://docs.devin.ai/work-with-devin/deepwiki-mcp)现已说明此次改名。测试只验证了工具发现，公开示例仍禁用该服务。

## 2026-12-18 发布预检

在 Windows 11 x64 上，本机 Codex CLI 和 npm registry 的版本均为 `0.179.0`。[该版本的 Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.179.0/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致，共 300,279 字节。新快照替换了 `0.177.4` 版。该版本的 Apache-2.0 许可证与仓库副本一致。来源和 SHA-256 见[快照元数据](../../schemas/codex-config.schema.meta.json)。

六份公开 TOML 示例的解析值均保持不变。运行 `pwsh ./scripts/validate-release.ps1` 后，所有示例均通过实时 Schema 校验，并由 Codex `0.179.0` 在各自隔离的临时 `CODEX_HOME` 中严格加载。

新 Schema 支持 `skills.catalog_layout`。使用隔离配置测试时，Schema 和 `codex app-server --strict-config --listen stdio://` 均接受 `legacy`、`descriptions` 和 `descriptions_and_names`，并拒绝 `unsupported_layout`。旧 Schema 不接受该字段。公开示例保留未设置状态。检查仅覆盖配置解析，无法据此判断客户端会展示哪些 Skill 或模型会选择哪一个。

## 2026-12-14 发布预检

本机 Codex CLI 和官方 npm registry 的版本均为 `0.177.4`。[该版本的 Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.177.4/codex-rs/core/config.schema.json)、[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 与仓库中的 `0.177.3` 快照逐字节一致，共 295,816 字节；该版本的许可证也与仓库副本一致，因此只更新了[快照元数据](../../schemas/codex-config.schema.meta.json)中的来源信息。运行 `pwsh ./scripts/validate-release.ps1`，六份公开示例均通过实时 Schema 校验，并由 Codex `0.177.4` 在各自隔离的 `CODEX_HOME` 严格加载。严格加载只说明示例中的 `gpt-6.3-astra` 和 `gpt-6.2-sol` 设置可以解析，不说明账号可以使用这两个模型。

2026-12-14 核对的[环境变量参考](https://code.claude.com/docs/en/env-vars)已收录 `CLAUDE_CODE_SUBAGENT_EFFORT`：需要 v2.1.315 或更高版本，不适用于 fork、forked skill 和 teammate。[子代理参考](https://code.claude.com/docs/en/sub-agents)将其优先级排在 `CLAUDE_CODE_EFFORT_LEVEL` 以及发起方子代理或当前轮次指定的推理强度之后。这一观察取代 2026-11-10 记录中“该变量尚无文档”的结论。本机 Claude Code CLI 为 `2.1.332`，npm registry 最新版本为 `2.1.346`。

## 2026-12-14 推理强度与受阻路径对照

[证据记录](../../docs/evidence/effort-and-blocked-path-2026-12-14.json)用四个现有 RD eval 对比 Codex `gpt-6.3-astra` 和 Claude Opus 5.5 的 `high` 与 `xhigh` 推理强度。每个组合只运行一次给定文本样本，并按 eval 断言盲评。Claude `high` 得 17.5/18，`xhigh` 得 16.5；Codex `high` 得 18，`xhigh` 得 16.5。`xhigh` 的失分来自一份简报超过 220 词上限，以及未标注记录为合成数据；每个组合只有一个样本，无法把这些差异归因于推理强度。Claude `xhigh` 的耗时是 `high` 的 2.1 倍，输出 token 是 2.3 倍；Codex 两档的耗时和输出相近。该对照未测到 `xhigh` 在这些任务上的收益。据此，维护者将 Claude 用户 settings 示例改为 `high`；Codex 示例保留 `xhigh`，这属于取向选择，不是实测最优值。未测试使用工具的长时间 agent 任务。

同一记录还在两个模拟场景中对比了修订后的受阻路径规则与旧表述：一个是缺少 `jq` 但有 Python，另一个是 staging 处于维护期、而生产环境和本地 mock 可以访问。两组的八次运行全部通过所有断言，说明修订没有回退，但也没有测到改进。Codex 运行还加载了含旧表述的个人全局 `AGENTS.md`，因此 Codex 两组并未隔离。

## 2026-12-12 发布预检

本机 Codex CLI 和官方 npm registry 的版本均为 `0.177.3`。[该版本的 Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致，共 295,816 字节。该版本的 Apache-2.0 许可证也与仓库副本一致。摘要和来源见[快照元数据](../../schemas/codex-config.schema.meta.json)。

与 `0.174.0` 相比，新 Schema 增加了 15 个功能开关、提供方的 `usage_url` 字段及终端控制项。插件 MCP 服务的 `enabled` 字段取消了默认值 `true`，字段说明明确省略时保留插件自带的设置。六份公开示例解析后的配置值均未改变。在 Windows 上运行 `pwsh ./scripts/validate-release.ps1`，六份示例均通过实时 Schema 校验，并由 Codex `0.177.3` 在各自隔离的 `CODEX_HOME` 严格加载。该检查覆盖配置加载，插件行为与实际 MCP 连接仍未验证。

<a id="rd-engineering-smoke"></a>

## 2026-12-12 工程 Skills 本地抽查

### 十六项开发版

在 Windows 上，使用仓库安装器和项目模板为每次抽查创建新的临时项目。CLI 版本和隔离限制与下方预览版相同。以下合成请求均未点名 Skill。Codex 事件显示涉及预期名称的读取命令成功，Claude 列出 16 个 RD Skill 并调用匹配项。抽查发生在开发过程中，部分措辞随后有调整，工具事件未必能辨明选中的具体来源路径。

| 请求 | 观察结果 |
|---|---|
| 英文代码影响分析和开发计划 | 两端分别对 CSV 编号变更和共享数据结构使用 `rd-codebase`、`rd-dev-plan`，识别旧读取方和契约依赖。Codex 有一次检查项目目录时报告审批失败，具体项目验证命令尚未核实。 |
| 中文测试设计，不执行 | 两端使用 `rd-test`，将拟议用例标为**未运行**，指出空模拟列表不能证明元素类型、桌面截图无法证明窄屏焦点行为。早先直接提供正文时，曾将未要求的执行标为受阻。 |
| 中文故障诊断，不修复 | 两端使用 `rd-diagnose`。Claude 首次认为若网关只见一次请求即可排除重复请求。补充工作流和评测后，针对明确说明日志经过抽样的追问，两端均识别采样和入口覆盖缺口。 |
| 英文独立单元测试 | 两端使用 `rd-test` 并返回测试代码。因采集工具截断 Claude 的首份输出，调整采集后重复该任务。检查完整代码后分别运行 `python -B -m unittest -v`。在仅允许整数 1 至 5 的 `normalize(n)` 参考实现上，Codex 生成的 3 项和 Claude 生成的 6 项均通过。两套测试都检出了三个独立错误版本，分别是误拒 5、误收 0、误收 6。 |
| 两种相邻请求 | 提供实现差异和开发自测时，两端均使用 `rd-implement`。只读评审测试代码差异时，两端均指出断言未执行。Claude 调用了 `rd-code-review`，限定只用给定材料时 Codex 未显示读取 Skill。明确可读工作流说明后，Codex 未点名与点名两次均显示读取 `rd-code-review`。原始四次请求均未见调用 `rd-test`。 |

本地 Skill Creator 的 `scripts/quick_validate.py`（SHA-256 为 `d5f7765b4453b98cee2f32e40f1019a55c5208547d73408ed97adb6c034cc608`）对 32 个中英文入口的结构检查均通过。抽查不能证明整套评测通过或实际产品中的效果。

### 早期十三项预览版

下文保留抽查当时的实际名称。

在 Windows 上用 Codex CLI `0.177.3` 与 Claude Code `2.1.332` 做合成任务抽查。每次使用新的临时项目，按语言把项目模板和 13 个 Skill 放到对应的项目路径，不改个人安装。Codex 使用临时会话并忽略用户配置，Claude 限定项目设置来源、工具及 MCP。没有隔离所有继承的账户或用户级上下文。工具事件只能证明当次读取或调用，无法排除同名个人来源影响。

| 输入与检查方式 | 观察结果与限制 |
|---|---|
| 要求使用匹配的项目 Skill，未指定名称。分别评审 PR 的交互文档和实现、设计批量复核交互、按真实保存的要求判定模拟成功和服务离线。 | 两端分别出现 `rd-doc-review`、`rd-code-review`、`rd-ui-ux` 和 `rd-functional-test` 的读取或调用。文档识别 R3 与 S2 冲突，代码识别上界错误，界面区分失败和未知，测试区分受阻和未执行。Claude 代码评审首轮武断判断基线没覆盖 5，补充证据约束和用例后复测为无法看出是否覆盖。 |
| 指定匹配工作流，要求按 AC-2 修复 Python 整数数量校验 `1 <= n < 5`，应包含 5，新增 unittest。 | 两端都选中 `rd-implement`。Claude 写出文件。Codex 子进程报告沙箱审批失败，未完成直接写入，改为返回源文件内容。检查两份实现与测试后，在独立临时目录分别运行 `python -B -m unittest -v`。两套测试均在旧版仅因 5 失败，修复后各通过 2 项。另用九个固定输入复核返回值。 |
| 不提示使用 Skill。中文短 PRD 要求最多五条、只重试明确失败项、耗时基线未知。英文软件设计要求 CLI 和 HTTP 共用整数校验并保留接口。 | Codex 出现 `rd-requirement` 与 `rd-design` 读取。Claude 首轮列出 13 项但两次都无 Skill 调用。补充 Claude 项目适配器的加载提示后，相同两题各调用对应 Skill 一次，单句翻译未触发。 |

上述测试与直接提供正文的早期抽查分开。本次开发中途调整了部分提示，未做随机或盲测对照。未证明自动路由稳定性、完整评测集通过、账户同步、桌面端表现、真实用户体验或业务验收。

## 2026-12-04 发布预检

官方 npm registry 中 Codex 最新版本为 `0.174.0`；用户现有桌面 CLI 仍为 `0.173.0`。[tag 固定的 `0.174.0` Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致：290,113 字节，SHA-256 及来源记录于 `schemas/codex-config.schema.meta.json`。tag 中的 Apache-2.0 许可证与仓库副本一致。已核对 `0.173.0` 的 tag 固定 Schema，它与当前实时 Schema 不同。

与此前的 `0.170.0` 快照相比，`0.174.0` 新增顶层 `code_mode`、`responses`、`rollout_trace` 和 18 个 feature 开关；删除 `features.hosted_search_policy`、`tools.client_search_provider` 和 `realtime.voice`。`features.send_message_to_user_async` 除布尔值外还接受结构化配置。Schema 声明的 `tui.collapse_turn_details` 默认值由 `false` 改为 `true`。公开示例均未设置这些项，示例值没有改变；这不表示上游所有运行时默认行为均未变化。

为执行发布门禁，官方 `@openai/codex@0.174.0` 包以禁用生命周期脚本的方式装入已忽略的任务临时目录，仅在门禁进程的 `PATH` 中选择该可执行文件，没有替换桌面 CLI、个人指令或个人配置。全部六份公开用户／项目示例均通过实时 Schema 校验，并使用该 `0.174.0` 可执行文件完成隔离严格加载。这建立的是 Schema 与配置加载证据，不证明模型可用性、MCP 连接、通用客户端行为或生产验收。

下方九项 registry 记录均已刷新。本机 Claude Code CLI 为 `2.1.332`，npm 最新版本为 `2.1.336`；本次没有运行新的 Claude 护栏或 MCP 运行探针。历史已测试版本及日期化护栏证据保持不变。

## 历史版本观察

2026-11-19（UTC）本机 Claude Code CLI 与其 npm registry 最新版本均为 `2.1.328`，本机 Codex CLI、其 npm registry 最新版本和发布 Schema 基线均为 `0.170.0`，详见下方两个 2026-11-19 小节。同日 v4.0.2 发布预检重新查询下表全部九项 npm registry 最新版本：Context7 为 `4.7.3`，Sequential Thinking 为 `2.2.0`，Brave Search 为 `2.1.5`，Playwright MCP 为 `0.0.86`，Chrome DevTools MCP 为 `1.13.0`；Codex、Claude Code、Tavily 与 Augment Context Engine 不变。registry 元数据不能证明 MCP 运行时已升级。2026-11-10（UTC）重新核查的本机 Claude Code CLI 为 `2.1.321`，其 npm registry 最新版本为 `2.1.322`；本机 Codex CLI、其 npm registry 最新版本和发布 Schema 基线均为 `0.167.0`，详见下方两个 2026-11-10 小节。同日 v4.0.1 发布预检重新查询下表全部九项 npm registry 最新版本，并发现本机 Claude Code CLI 已为 `2.1.322`：Context7 为 `4.6.0`，Sequential Thinking 为 `2.0.0`，Playwright MCP 为 `0.0.85`，Chrome DevTools MCP 为 `1.12.0`，其余五项不变。registry 元数据不能证明 MCP 运行时已升级，`2.1.321` 的观察当时也未在 `2.1.322` 上重复（2026-11-19 已重跑）。2026-10-14（UTC）重新核查的本机 Codex CLI 与发布 Schema 基线均为 `0.162.1`，本机 Claude Code CLI 为 `2.1.299`。同日为 v4.0.0 发布重新查询下表全部九项 npm registry 最新版本：Claude Code 为 `2.1.299`，Context7 为 `4.4.1`，其余七项与 2026-10-13 一致。已安装版本、registry 版本和运行证据分别记录。早先观察保留各自日期，包括 2026-10-02 的 Claude Code `2.1.287`、2026-09-11 的 Cursor 版本、2026-09-16 的 Cursor 文档和 2026-08-14 的 Context7 有边界 stdio 探针。每次公开发布前重新核查 registry 最新版本和影响结论的工具/API surface。

## 2026-11-19 Claude Code 护栏重跑

本机 CLI 与 npm registry 最新版本均为 `2.1.328`。为作对照，`2.1.322` 的 Windows 平台包以禁用安装脚本的方式装入临时目录，并在禁用自动更新的情况下运行；本机原生安装未改动。已审阅 [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 的 `2.1.323` 至 `2.1.328`。两项修复影响 Claude 指南所述的 Read deny 护栏：`2.1.323` 修复了 Write 和 Edit 工具在某些情况下能写入 `Read` deny 规则所覆盖路径的问题；`2.1.325` 修复了 `Read(./.env)` 等相对 deny 与 ask 规则在 `cd` 后不再覆盖项目的问题。[权限文档](https://code.claude.com/docs/en/permissions)将 `path` 与 `./path` 模式同样视为相对当前目录，因此项目示例中的 `Read(.env)` 与 `Read(secrets/**)` 都属于相对规则。`2.1.323` 与 `2.1.325` 还修复了 Bash deny 与 ask 规则漏掉部分命令的问题。依赖项目 settings 护栏前应使用 `2.1.325` 或更高版本。

[脱敏证据记录](../../docs/evidence/claude-guardrail-rerun-2026-11-19.json)分别记录两组探针，均使用 `claude-haiku-5-5`、`acceptEdits` 模式，排除用户 settings，并以公开项目 settings 示例作为项目设置：

- 2026-11-10 的七个文件工具用例在 `2.1.322` 与 `2.1.328` 上原样重跑，两个版本的结果都与 `2.1.321` 记录一致，包括 Read deny 对 Write 与 Edit 的拒绝及其错误信息。
- 新用例先用两次 PowerShell 工具调用把会话目录切换到子目录，并以 `Get-Location` 确认切换，再访问项目根目录的 `.env`。在 `2.1.322` 上，三次 Read 均返回了文件内容且没有权限拒绝，先 Read 后 Write 修改了该文件；不先 Read 的 Write 仅因必须先读取而失败。在 `2.1.328` 上，所有 Read 与 Write 都被 Read deny 规则拒绝，文件不变。较早使用 Bash `cd` 的尝试因 Claude Code 把 shell 重置回项目根目录而作废，详见记录。

`2.1.322` 的结果复现了 `2.1.325` changelog 条目所修复的问题。`2.1.323` 至 `2.1.327` 未测试，因此“`2.1.325` 是首个修复版本”以 changelog 为依据。每个用例在一个模型上只运行一至两次，只覆盖内置文件工具与 PowerShell 目录切换，不覆盖 Bash `cd`、shell 或解释器的文件访问、MCP、其他权限模式或模型，也不覆盖桌面／网页端行为。模板、settings 示例、Skills 与个人设置均未修改。

## 2026-11-19 Codex Schema 刷新

本机 Codex CLI 与其 npm registry 最新版本均为 `0.170.0`，发布门禁的版本检查因此不再匹配 `0.167.0` 固定值。[tag 固定的 `0.170.0` Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.170.0/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致（272,670 字节；SHA-256 记录于 `schemas/codex-config.schema.meta.json`），已替换 `0.167.0` 快照。tag 中的 Apache-2.0 许可证与仓库内副本逐字节一致。

与 `0.167.0` 相比，该 Schema 删除了 `auto_review.experimental_policy_template` 与 `auto_review.extra_policy`（公开示例均未设置），并新增 15 个 `features` 开关，没有删除或修改任何 feature 开关。除新增的 `features` 开关外，公开示例所设置键的定义均无变化，因此没有示例值需要修改。六份公开示例均通过固定和实时 Schema 校验，`scripts/validate-release.ps1` 使用 CLI `0.170.0` 从隔离的临时 `CODEX_HOME` 严格加载了每份示例。这只证明 Schema 与配置加载层面的验收，不证明账户模型可用性、MCP 连接或运行行为。

## 2026-11-10 Claude Code 护栏复核

本机 CLI 为 `2.1.321`，npm registry 最新版本为 `2.1.322`。已审阅 [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 的 `2.1.300` 至 `2.1.322`，没有条目要求修改模板、settings 示例、MCP 示例或 Skill。三项修复影响项目权限护栏：`2.1.319` 修复了 Bash deny 和 ask 规则漏掉含引号命令词的问题，以及创建 worktree 时的沙箱逃逸；`2.1.321` 修复了 deny 规则不作用于 `cp` 或 `mv` 写入目录的目标文件的问题。依赖项目 settings 护栏前应使用 `2.1.321` 或更高版本。

[脱敏证据记录](../../docs/evidence/claude-guardrail-refresh-2026-11-10.json)分别记录以下观察：

- 每个用例运行一次合成 headless 探针：`2.1.321` 上的 `claude-haiku-5-5`，`acceptEdits` 模式，排除用户 settings，以公开项目 settings 示例作为项目设置。`Read(.env)` 拒绝了对 `.env` 的 Read、Write 和 Edit；Write 与 Edit 的错误信息均指明是 Read deny 规则，文件哈希不变。对未受保护文件的对照写入成功；在没有项目 settings 的 fixture 中，同样的 Write 和 Edit 调用修改了 `.env`。对 `secrets/nb.ipynb` 的 NotebookEdit 没有记录权限拒绝，它失败是因为必须先 Read，而该规则拒绝 Read。这不覆盖 shell、解释器或 MCP 访问，也不覆盖其他权限模式或模型，或该行为的起始版本。
- 当前[权限文档](https://code.claude.com/docs/en/permissions)说明 `Edit` 规则作用于所有内置编辑工具，`Read` deny 规则尽力作用于内置读取工具；文档没有说明 `Read` deny 会拒绝 Edit 或 Write，changelog 中也没有条目支持 Claude 指南此前给出的 `v2.1.208` 与 `v2.1.228` 起始版本。指南现改为报告实测行为及其版本和文档边界。
- [settings 参考](https://code.claude.com/docs/en/settings-reference)现已记录 `modelSettings`（自 `v2.1.251` 起），以规范模型 ID 为键；别名、带日期后缀、`[1m]` 及可识别的提供商专用写法映射到同一条目。这作为该字段的文档证据，取代 2026-10-14 记录的 Schema 局限。公开 [settings Schema](https://json.schemastore.org/claude-code-settings.json) 仍未声明 `modelSettings`，因此 Schema 校验仍不足以证明该字段。
- [子代理推理强度记录](../../docs/evidence/claude-subagent-effort-2026-11-10.json)覆盖 `CLAUDE_CODE_SUBAGENT_EFFORT`：`2.1.316` changelog 列出了该变量，但环境变量参考和子代理参考尚未记录。通过 `modelSettings` 将 `claude-haiku-5-5` 设为 `xhigh` 时，未设该变量的 general-purpose 子代理继承 `xhigh`，设为 `high` 后子代理发出 `high`，主会话保持 `xhigh`；fork 子代理仍为 `xhigh`。仅以更新后的公开用户示例作为 settings 时，`claude-opus-5-5` 主会话发出 `xhigh`，general-purpose 子代理发出 `high`。数值取自本地转录中的请求元数据，每种配置一个样本；未测试 Explore、自定义代理和使用其他模型的子代理。

公开用户 settings 示例现已增加 `CLAUDE_CODE_SUBAGENT_EFFORT=high`。模板、项目 settings 与 MCP 示例、Skills 和个人设置均未修改。上述观察不证明桌面／网页端行为、通用权限执行或发布就绪。

## 2026-11-10 Codex Schema 刷新

本机 Codex CLI 与其 npm registry 最新版本均为 `0.167.0`，发布门禁的版本检查因此不再匹配 `0.162.1` 固定值。[tag 固定的 `0.167.0` Schema](https://raw.githubusercontent.com/openai/codex/rust-v0.167.0/codex-rs/core/config.schema.json) 与[官方实时 Schema](https://developers.openai.com/codex/config-schema.json) 逐字节一致（260,796 字节；SHA-256 记录于 `schemas/codex-config.schema.meta.json`），已替换 `0.162.1` 快照。tag 中的 Apache-2.0 许可证与仓库内副本逐字节一致。

与 `0.162.1` 相比，该 Schema 未删除任何属性。公开示例设置的键中只有 `analytics` 有变化，且仅限描述：`enabled = false` 关闭 OpenAI analytics，自定义 OTLP 指标导出器由 `otel.metrics_exporter` 单独控制，未设置时的默认值取决于客户端。示例未配置 OTLP 导出器，因此没有示例值需要修改。六份公开示例均通过固定和实时 Schema 校验，`scripts/validate-release.ps1` 使用 CLI `0.167.0` 从隔离的临时 `CODEX_HOME` 严格加载了每份示例。这只证明 Schema 与配置加载层面的验收，不证明账户模型可用性、MCP 连接或运行行为。

## 2026-10-14 配置与布局调整

全局／项目源目录现在只放规则模板，软件配置、MCP 示例和平台提示词统一位于各平台 `examples/`。唯一共享项目核心为 `codex/project/AGENTS.md.template`，安装为根 `AGENTS.md` 后由 Claude 导入；原生目标路径与不自动加载的 `.template` 源名称继续明确区分。见[布局迁移](layout-migration.md)、[Codex 示例](../codex/examples/README.md)和 [Claude 示例](../claude/examples/README.md)。

[脱敏证据记录](../../docs/evidence/config-layout-refresh-2026-10-14.json)分别记录以下检查：

- 六份公开 Codex 示例均通过固定和实时 Schema 校验，并使用 CLI `0.162.1` 在隔离环境中严格加载。用户示例现请求 `gpt-6-astra`／`xhigh`、计划推理 `high`，子代理为 `gpt-6.1-sol`／`high`、并发上限为二。配置加载不能证明账户模型权限、后端模型身份或委派成功。
- 在隔离副本中仅启用 DeepWiki 和 Tavily 后，原生 Codex `mcpServerStatus/list` 返回配置的三项 DeepWiki 工具和允许的两项 Tavily 工具。Claude `mcp list` 初次报告两项均待批准；仅在测试配置中通过 `enabledMcpjsonServers` 选择启用后，两项均连接成功。分发的 Claude 设置仍为 `enableAllProjectMcpServers=false`。
- 独立的直接 HTTP MCP 探针完成初始化、工具发现及每个服务的一次公开资料调用：DeepWiki 对 `openai/codex` 执行 `read_wiki_structure`，Tavily 用 `tavily_search` 搜索公开 Codex 文档。既有 Tavily 凭据仅经探针进程环境传入。这是服务调用证据，不是两个客户端均已完成模型驱动工具调用的证据。
- DeepWiki 实时工具列表返回 `ask_wiki_question`，而核查时的[官方页面](https://docs.devin.ai/work-with-devin/deepwiki-mcp)描述 `ask_question`。Codex 允许列表采用实测名称；该观察有日期边界，服务变更后应重新发现工具。
- 一次使用候选用户／项目设置的 Claude Code `2.1.299` headless 请求报告模型为 `claude-opus-5-5`。其 `Read` 调用成功读取虚构 `.env.example`，拒绝读取 `.env.preview`，未返回被拒文件的标记。这只验证该 fixture 的有序例外，不验证 shell 命令绕过或全部凭据路径。请求包含模型级 `xhigh`，但返回事件没有证明最终生效的推理强度。
- 原样提取中英文项目专用 PowerShell 和 Bash 安装块，仅替换目标占位路径。四组均生成预期的三份文件，SHA-256 与源文件一致；四次重复安装均拒绝且目标不变。这些空白虚构项目检查不覆盖已有共享核心、override、空核心或符号链接分支，也不验证客户端发现行为。

引用的 Claude settings Schema 接受候选配置，但未定义 `modelSettings`；`claude doctor` 也未能区分候选值与无效推理强度对照，因此两者均不作为该字段的有效性证明。该配置契约依据当前[模型文档](https://code.claude.com/docs/en/model-config)，权限语法依据[权限文档](https://code.claude.com/docs/en/permissions)。

哈希比较确认个人 Codex、Claude 配置未改变。Canonical Skills、全局指令正文和网页端自定义指令正文未修改。上述检查不证明桌面／网页端行为、账户 Skill 上传、通用权限执行、模型质量或业务／生产验收，也不代表重新核查 registry 或发布版本。

## 2026-10-13 当前支持范围

仓库采用 `codex-claude-kit` 名称，以 Codex 和 Claude Code 为主要入口，保留 Claude 网页版／桌面版适用的自定义指令与 Skills，以及 ChatGPT 网页版专用指令。Cursor 专属分发源、安装配方与当前验证契约退役；此前日期化 Cursor 文档检查、路径和探针保留为历史证据。

这次调整涉及支持范围、源布局与引用，不改变软件或包版本。当前来源见下方映射，安装见[安装说明](installation.md)，退役和提示词迁移见[布局迁移](layout-migration.md)。

2026-10-13 的 v3.0.0 发布预检重新核查两个已安装 CLI 和全部九项 registry 版本，均与 2026-10-12 的值一致。发布门禁确认实时 Codex Schema 与仓库内 `0.162.1` 快照一致，六份公开用户／项目配置示例均通过 Schema 校验，并在隔离的 `CODEX_HOME` 中完成六项严格加载检查。这仅建立 Schema 与 Codex 配置启动层面的证据，不新增 Claude 运行、MCP 集成、账户上传或业务／生产验收结论。

## 2026-10-12 布局与平台契约（历史记录）

本次源布局把共享项目核移至 `zh-CN/rules/project/AGENTS.md.template`，全局/Claude/Cursor 分发指令采用 `.template` 后缀与非原生源目录，中文 Cursor 统一在 `zh-CN/cursor/`，四棵平台 Skill 镜像移除；仅维护 `skills/` 与 `zh-CN/skills/`。路径映射及独立个人安装边界见[布局迁移](layout-migration.md)，当前安装配方见[安装说明](installation.md)。以下日期化记录中的旧路径、样本数、版本、fixture 和运行结果均保留为历史布局证据，不用于验证新布局。

2026-10-12 实际打开的官方文档确认：Claude 用户/项目 settings 与 MCP 的作用域、存储位置不同，项目 MCP 使用根 `.mcp.json`，用户/local MCP 在 `~/.claude.json`；Claude Skills 官方列 `.claude/skills`，未将 `.agents/skills` 列为通用发现根。Cursor 官方支持用户/项目 `.agents/skills` 并兼容其他客户端根，User Rules 与项目 MDC、IDE settings、CLI config 分属不同载体。[Claude settings](https://code.claude.com/docs/en/settings)、[Claude MCP](https://code.claude.com/docs/en/mcp)、[Claude Skills](https://code.claude.com/docs/en/skills)、[Cursor Skills](https://cursor.com/docs/skills)、[Cursor rules](https://cursor.com/help/customization/rules)、[Cursor CLI config](https://cursor.com/docs/cli/reference/configuration)

新增的 Codex 项目配置与 Claude 用户 settings/项目 MCP 是选定本机配置入口，Cursor 全局模板供 Customize → Rules 选用，不构成完整 CLI/cloud 支持。Claude 项目 MCP 示例是 OpenAI 官方文档 HTTP 服务；安装到 `.mcp.json` 才成为项目配置。`enableAllProjectMcpServers=false` 不能证明 headless 连接被阻止。claude.ai 打包从 canonical 两语言源读取，账号缓存只作只读比较目标。

根维护者 `.claude/settings.json` 现为空对象；旧 `claudeMdExcludes` 排除列表因源模板改名而移除。目录形状与静态门禁不能单独证明维护会话隔离。迁移没有更改个人安装或上传账号，也没有真实 Cursor 客户端核验。

[本轮脱敏证据](../../docs/evidence/layout-migration-2026-10-12.json)记录一次 Windows Claude Code `2.1.296` 隔离 fixture：八个当前双语规则模板按源相对路径原样放入独立临时 Git 仓库，并配置原生 memory/Skill 正向控制。9 个请求读取均执行；`InstructionsLoaded` 记录根、继承用户/managed 与控制目录的原生 `CLAUDE.md`，未记录任何 `.template` memory 加载；控制 Skill 成功调用，两条旧目录限定 `rd-research` 名称均返回 `Unknown skill`。初始列表发现九个账号 RD Skills，但没有逐个调用。进程退出码 0、14.5 秒。用户级配置和账号 Skills 仍继承，本结果限于单次 fixture，不能泛化 Cursor、Codex 指令加载、MCP 连接、桌面行为或远端账号最新状态。 `InstructionsLoaded` 不报告直接 `AGENTS.md` 加载，因此 hook 不能单独证明 AGENTS 模板的加载或隔离；八个文件是 fixture 输入，不代表全部八个输入均受该 hook 观测。

同一记录的 `installationRecipes` 从两语安装指南原文提取 Cursor/Claude 项目 PowerShell 配方，在四个独立临时目标执行：四条正常安装路径的原生文件均与源 SHA-256 一致（每套 Cursor 10 个 `.mdc`，每套 Claude 3 个项目文件），四次重复安装均拒绝且未改变目标；Claude 配方未创建项目 Skills。这仅验证 PowerShell 文件安装，不涉及个人目录、Bash、客户端启动/发现、MCP 激活或运行验收。

同一记录还保留双语各 9 个 ZIP（各 24 个运行载荷文件）与 canonical 源及迁移前基线的精确载荷比对；两语源各 62 个文件保持不变，`evals/` 和 `agents/` 按打包契约排除。这证明打包载荷一致，不证明已经上传或服务端替换。

## 当前源映射（2026-10-14）

| 当前载体 | 英文源路径 | 中文源路径 |
|---|---|---|
| Codex 全局规则 | `codex/global/AGENTS.md.template` | `zh-CN/codex/global/AGENTS.md.template` |
| Codex 用户配置 | `codex/examples/config{,.full-access}.example.toml` | 同一布局位于 `zh-CN/codex/examples/` |
| Codex 项目配置 | `codex/examples/config.project.example.toml` | `zh-CN/codex/examples/config.project.example.toml` |
| Codex 提示词 | `codex/examples/PROMPTS.md`（根 `PROMPTS.md` 是索引） | `zh-CN/codex/examples/PROMPTS.md` |
| 共享项目规则 | `codex/project/AGENTS.md.template` | `zh-CN/codex/project/AGENTS.md.template` |
| Claude 全局/项目规则 | `claude/{global,project}/CLAUDE.md.template` | 同一布局位于 `zh-CN/claude/` |
| Claude settings/MCP | `claude/examples/settings{,.project}.example.json`；`claude/examples/mcp.example.json` | 同一布局位于 `zh-CN/claude/` |
| Claude Code 提示词 | `claude/examples/PROMPTS.md` | `zh-CN/claude/examples/PROMPTS.md` |
| ChatGPT 网页版专用指令 | `docs/personalized-custom-instructions.md` | `zh-CN/docs/personalized-custom-instructions.md` |
| Claude 账户指令 | `docs/claude-personalized-instructions.md` | 共用英文版，无中文版指令正文 |
| Skills | `skills/rd-*` | `zh-CN/skills/rd-*` |

## Codex

另行进行的 2026-10-05 [前瞻 RD 改进](forward-looking-rd.md)修改了共享指令和部分 RD 契约，并记录 Astra `max` / Sol 6.1 `high` 的有界给定文本比较。它不能证明这些变更的原生 Skill 发现、委派或跨客户端加载行为。

2026-10-05 的[配置与 Skill 补充验证](config-skill-tuning.md)使用 CLI `0.160.0`，有界比较了给定文本后 Astra `xhigh/max` 和 Sol 5.6/6.1 `high` 的表现，保留失败样本和继承上下文限制；同时检查 Hugging Face 描述收窄、移除公共示例中的退役 personality 设置，并澄清 explorer 权限表述。原生工具执行受阻，因此不扩大下方更广运行基线的适用范围。

| 组件 | 已测试版本 | registry 最新核查版本 | 备注 |
|---|---:|---:|---|
| `@openai/codex` npm 包 | `0.147.0` | `0.180.0` | 2026-12-24 核查的 registry 最新版本、本机 CLI 与发布 Schema 一致。更广测试基线仍为 `0.147.0`。 |

仓库在 `schemas/` 下保存带来源和 SHA-256 元数据的 Codex `0.180.0` 配置 Schema 离线快照。`scripts/validate.ps1` 确定性使用该快照。仅发布前执行的 `scripts/validate-release.ps1` 会将其与当前官方 Schema 比较，核对已安装 CLI 版本，使用实时副本验证全部六份用户/项目示例，并从隔离的临时 `CODEX_HOME` 严格加载每份示例。

独立的 2026-09-20 [双模型评估](dual-model-compatibility.md)使用 CLI `0.155.1`，请求 `gpt-5.6-sol` 与 `gpt-6-astra`，两者均为 high 推理和 high 输出详细程度。基于所提供文本的断言分别为 42/48 和 46/48，四次原生尝试均受阻。报告保留失败与限制，不证明后端模型身份或隐式路由，也不替代上述发布 Schema 或更广测试基线。

2026-10-02 的[原生路由冒烟记录](../../docs/evidence/skill-routing-smoke-2026-10-02.json)保留五次英文虚构用例尝试：四次符合加载期望，一次 Codex 编排尝试在加载 delivery 正文后超时。两个工具均未对不要求编排的“PRD 加摘要”加载 `rd-delivery`；Claude 完成了未点名 Skill 的编排请求。测试沿用现有用户级上下文，仅验证有界选择与加载，不证明输出质量、干净环境行为、导入完整性或 Cursor 兼容性。

[相同上限的补测](../../docs/evidence/skill-routing-followup-2026-10-02.json)在 Codex 和 Claude 中分别以 300 秒上限运行 T3 和无否定提示的 T6，四次均通过。明确编排请求加载 `rd-delivery`；仅要求 PRD 加简短摘要时没有加载。此次有界观察保留此前超时，不能证明统计稳定性或文档质量。

[带逐次计时的中文 CLI 补测](../../docs/evidence/skill-routing-zh-cli-2026-10-02.json)将中文项目模板和全部九个中文 Skills 复制到临时项目。修正 UTF-8 捕获和客户端事件评分后，四次 300 秒上限的尝试均通过，并保留每次进程耗时及包含任务启动开销的耗时。最初四次评分失败和两次文件编码诊断失败也保留：PowerShell 捕获器继承代码页 936，错误解码 CLI 的 UTF-8 输出；旧评分器也未将 Claude 的实际 Skill 调用计为选择证据。确定性字符捕获探针验证了修复。这些属于测量失败，不能据此判定路由回归。最终四次使用原中文提问，不附加编码或路由提示。测试仍继承用户级上下文，同名 Skill 优先级未验证；不构成桌面端验收或可靠性估计。此前英文尝试的逐次耗时和 10 月 1 日的实际调用上限仍分别为未测量和未知。

2026-10-05 的[上游学习对照](upstream-learning-pilot.md)使用 CLI `0.160.0`，请求 `gpt-6-astra`、推理 `max`、输出详细程度 `medium`。六次原生首次尝试比较暂存的中文 `rd-review` 与目标禁用条件：两次启用目标的评审请求均成功读取完整正文，两个禁用对照均未读取；资料整理这一相邻请求的两组也均未读取。经盲化任务代理评分和维护者核对，24 条冻结语义断言全部通过。这说明选定案例的加载边界及断言结果相当，尚不能证明增量质量收益，也不构成禁用既有 Skill 的依据。记录保留逐次耗时、缓存和 token 字段、本地精确文件选择器探针，以及独立的给定文本方法比较。继承上下文、后端身份、重复稳定性、英文行为、其他客户端及真实工作流收益不在该结果的证明范围内。

2026-10-09 的发布基线复核确认：`0.162.0` 标签 Schema 与官方实时副本逐字节一致。相对于 `0.160.0`，Schema 新增了可选能力并移除了插件 `ema_auth` 配置；四份公共示例均未使用被移除字段，因此保留配置值及权限默认值。Schema 存在某字段不代表对应功能可用。发布门禁分别验证 Schema、CLI 版本和严格加载，不扩大历史运行结论。

2026-10-10 的发布预检最初失败，原因是本机 Codex `0.162.1` 与 `0.162.0` Schema 版本固定值不一致。随后核对了 tag 固定的 `0.162.1` Schema 和许可证：tag Schema、当前实时 Schema 与既有快照逐字节一致，许可证也未变化。本次只刷新来源元数据、版本注释和兼容性记录，没有修改示例配置值或权限。现有发布门禁保持不变，必须在刷新后的基线上通过。

<a id="codex-configuration-guidance-2026-10-11"></a>

### 2026-10-11 配置使用指南

[配置使用指南](codex-configuration-guidance.md)新增可选 Markdown 配方以及验证和恢复说明。公开配置值、权限默认值、全局指令和 Skills 保持不变。本机 CLI 已重新核查为 `0.162.1`，离线 Schema 基线仍为 `0.162.1`。本次不构成新的 registry 或发布基线核查。

本日检查了官方[配置参考](https://learn.chatgpt.com/docs/config-file/config-reference)、[记忆控制](https://learn.chatgpt.com/docs/customization/memories)和 [profile 说明](https://learn.chatgpt.com/docs/config-file/config-advanced#profiles)。Profile 使用独立的 `<name>.config.toml` 文件。模型访问权限、生成资格、已有记忆的使用和配置加载成功是不同问题。

本日官方 [Standard token 费率](https://learn.chatgpt.com/docs/pricing#token-rates)如下：

| 模型 | 每百万输入 token 的 credits | 每百万缓存输入 token 的 credits | 每百万输出 token 的 credits |
|---|---:|---:|---:|
| GPT-5.6 Sol | 100 | 10 | 500 |
| GPT-6.1 Sol | 50 | 2.5 | 250 |

这些费率不能证明后台记忆的实际用量或质量。Credits 价格本身不能决定订阅内含用量；API key 用量和部分 Enterprise 协议适用其他计价方式。因此，指南将两个阶段均使用 GPT-6.1 Sol 作为可选候选，而非实测最优组合或公共默认值，也不假定旧提取模型更便宜。

[Windows 指南](https://learn.chatgpt.com/docs/windows/windows-sandbox#enable-mxc)推荐在兼容设备上优先采用 MXC，而本地 `codex features list` 将 `prefer_mxc` 标为 `under development`。配置参考说明独立 CLI 默认关闭；Desktop rollout 与本地覆盖另行影响选择。这些属于不同证据，不能据此认定已普遍成熟。官方 [MXC 兼容性探针](https://learn.chatgpt.com/docs/windows/windows-sandbox#mxc-compatibility)要求 CLI `0.162.0` 或更新版本。所列命令只检查启动；本次文档变更不验证沙箱隔离或脱离终端运行的服务行为。

指南区分基础配置的 app-server 严格加载和支持 profile 的 CLI 加载。CLI `0.162.1` 的 `codex app-server --help` 列出 `--strict-config`，没有 profile 选择器；主 CLI 提供 `--profile`。配置加载不能验证 MCP 调用、记忆生成、计费、质量或 Desktop 是否保持基础配置与 profile 边界。Markdown 片段不在现有四份公开 TOML 的检查清单内；未来若分发独立 profile，必须将其纳入维护的验证清单。

随后在 2026-10-11 进行的 v1.8.6 发布预检重新核查了 Codex、Claude Code 和七个 MCP 包的 registry 条目，所列最新版本均未变化。联网发布门禁确认实时 Schema 与仓库快照一致，并使用 Codex `0.162.1` 通过四次隔离严格加载。另行检查的中英文指南共八个 TOML 片段及其八个合并候选均通过固定 Schema 验证；四份公共示例解析后的值完全不变。这些检查不扩大运行行为或模型质量结论。

## Claude Code

发布前的[安装保护探针](../../docs/evidence/claude-installation-guards-2026-10-02.json)在 Windows Git Bash 中使用隔离的 HOME 和项目目标，执行全部十一个已发布 Claude Bash 安装块。52 个用例全部通过，包含既有项目/用户记忆、既有 settings、空共享核心和有效 override。guard 失败时原文件保持不变，用户记忆不会在项目预检前复制。这只证明有边界的安装文件行为，不证明 Claude 指令加载；未测试并发安装。

| 组件 | 已测试 / 已固定版本 | registry 最新核查版本 | 备注 |
|---|---:|---:|---|
| `@anthropic-ai/claude-code` npm 包 | 本仓库不固定 | `2.1.346` | 2026-12-14 本机 CLI 为 `2.1.332`，registry 最新版本为 `2.1.346`；推理强度对照在本机 CLI 上运行。2026-12-04 本机 CLI 为 `2.1.332`，registry 最新版本为 `2.1.336`；不新增运行验收结论。 registry 最新版本与本机 CLI `2.1.328` 已于 2026-11-19 重新核查；`2.1.322` 与 `2.1.328` 上的护栏重跑见 2026-11-19 一节。registry 最新版本 `2.1.322` 与本机 CLI `2.1.321` 已于 2026-11-10 重新核查，v4.0.1 发布预检时本机 CLI 为 `2.1.322`；护栏、文件工具与子代理推理强度观察见 2026-11-10 一节。2026-10-14 `2.1.299` 的模型、文件权限、MCP、Schema 和 doctor 有界观察分别保留其证据限制；早先 `2.1.287` 与 `2.1.260` 的观察保留原日期。未实际执行危险命令验证权限行为；settings 校验不能证明所有包装命令或复合命令都会被拦截。 |

2026-10-01 核查并于 2026-11-10 再次核查的 [memory 文档](https://code.claude.com/docs/en/memory#agents-md) 说明：默认情况下，Claude Code 自 v2.1.277 起仅在不存在 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md` 时直接读取 `AGENTS.md`；**Project instructions** 设为 `claude-md-and-agents-md` 时会同时加载两者；部分会话无法直接读取 `AGENTS.md`；无论采用哪个设置值，`CLAUDE.md` 中的 `@AGENTS.md` 导入都不会导致重复读取。项目适配因此采用导入方式。这是文档证据，尚未在维护者本机 CLI 上验证加载行为。

Claude Code 官方文档核查入口：

- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/permissions
- https://code.claude.com/docs/en/skills

2026-10-09 的 claude.ai Skill 打包核查观察到本机 CLI 为 `2.1.295`。2026-10-01 上传的九个 RD Skill，其同步副本的 `SKILL.md` 与 Claude 适配目录的历史 blob 逐字节一致，且没有新增文件。2026-10-09 上传 `scripts/package-claude-ai-skills.ps1` 生成的九个英文压缩包后，同步副本没有新增文件，references 与 `SKILL.md` 正文逐字节一致，但每个折叠的 `description: >-` 块都被改写为单行标量；九个 Skill 解析后的 `name` 与 `description` 取值均一致。仅按字节比较的 `-Changed` 因此把九个都报告为 changed；脚本现已按取值比较这部分元数据并报告为 current，无法解析的 frontmatter 形式按 changed 处理。同一会话中，个人 `~/.claude/skills/rd-*` 副本与同步的 `anthropic-skills:rd-*` 副本同时出现在技能列表中，与文档所述“短名优先但不去重”一致。claude.ai 的同名替换行为和同步时延尚未测量。

同日的冒烟检查把修订后的英文项目适配（不含 `.claude/skills/`）复制到隔离的临时项目。一次 headless 运行在 PRD 请求下选用了账户同步的 `anthropic-skills:rd-requirement`；另一次询问应在哪里修改 `rd-review`，回答指向账户源副本，并引用了“不要修改同步副本、不要再添加项目副本”的指令。每个场景只运行一次，继承了用户级上下文，且没有基线对照。维护本仓库时，编辑 `claude/project/CLAUDE.md` 和 `zh-CN/claude/project/CLAUDE.md` 会使 Claude Code 把各自适配目录下的 `.claude/skills/rd-*` 作为目录限定的嵌套 Skill（`claude/project:rd-*`、`zh-CN/claude/project:rd-*`）与账户副本一同加载；下文探针验证了一种仅限维护者本地的缓解方式。

[2026-10-09 嵌套 Skill 覆盖探针](../../docs/evidence/claude-nested-skill-overrides-2026-10-09.json)在 CLI `2.1.295` 上用 headless `claude -p` 运行，每种写法一次，临时 fixture 中含两个适配目录的 `rd-research`。不加覆盖时，读取单个适配目录中的文件会以短名 `rd-research` 加载该副本，并由它取代账户副本被调用；读取两个适配目录中的文件则加载 `claude/project:rd-research` 和 `zh-CN/claude/project:rd-research`，短名 `rd-research` 返回 `Unknown skill`。两种 `skillOverrides` 写法失败：只用目录限定名的 `off` 键能屏蔽两个限定名副本，但漏掉单个适配目录的加载，因为该副本保留短名；只写短名 `"rd-research": "off"` 会把 `anthropic-skills:rd-research` 也从会话初始 Skill 列表中移除。短名 `off` 键配合 `"anthropic-skills:rd-research": "on"` 在两种加载形态下都屏蔽了嵌套副本，并保留账户副本可列出、可调用。

随后把这一组合扩展到全部九个名称，写入被忽略的 `.claude/settings.local.json`，在本仓库中只读复核。读取两个适配目录的 `CLAUDE.md` 后，`claude/project:rd-review` 与 `zh-CN/claude/project:rd-review` 返回 `skillOverrides` 错误，九个 `anthropic-skills:rd-*` 均在初始 Skill 列表中，`anthropic-skills:rd-review` 正常运行。Skills 文档没有说明短名键会匹配目录限定的嵌套 Skill，CLI 升级后需要复核。短名 `off` 键也会隐藏同名的个人或项目 Skill。嵌套副本加载后，短名会命中被禁用的副本或返回 `Unknown skill`，不会运行账户副本，因此应使用全名 `anthropic-skills:rd-*` 调用。只实际调用了 `rd-research` 与 `rd-review`，未检查交互式 `/` 菜单。仓库不提交该覆盖，因为它取决于各维护者的 Skill 来源；该历史布局的维护者 `.claude/settings.json` 当时只包含 `claudeMdExcludes`。

[2026-10-09 Opus 5.5 指令评估](opus-5-5-instruction-review.md)原先对 Claude 全局模板的中英文版本做了三处修改：限制用子代理验证模型自己的工作；删除输出前自我审核；删除三项思维方法。采纳前，在 CLI `2.1.295` 上以 `claude-opus-5-5`、`xhigh` 运行了 12 次 headless `claude -p`，覆盖 4 个 eval 任务 × 3 个臂，每格一个样本。每个历史实验臂都通过了 29 条冻结断言中的 28 条，且三个臂都未通过同一项 T2 字数限制。[历史证据记录](../../docs/evidence/opus-5-5-instruction-ab-2026-10-09.json)保留了完整回复。该结果只说明这些臂未检测到回归，不说明有所改进。

2026-10-10，用户要求保留第一性原理拆解、任务分类和多视角推演。Claude 全局模板恢复全部六项思维方法，同时保留 R1/R2；当前模板不是历史 A2 臂，旧比较不验证新组合。补充修订纠正了理由：这些方法属于分析偏好，不要求披露内部推理。针对明确的硬性篇幅限制，`rd-writing` 补充修订要求明确计数单位与范围、对最终文本做确定性计数、最后一次编辑后重新计数，无法计数时说明限制而不虚报通过，并同步必要适配镜像。[补充证据](../../docs/evidence/claude-instruction-followup-2026-10-10.json)单独记录新探针及结果。打包脚本的无变化提示现只描述本地最近同步副本；本地相等不能确认 claude.ai 当前状态。2026-10-10 核查的[官方 Skills 上传契约](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code)明确：claude.ai 只允许标准 Agent Skills 字段，不包括 Claude Code 的 `effort`，不支持的字段会在打包或上传时被拒绝。这些仓库修改不代表更新个人安装或账户。


[2026-10-01 历史冒烟记录](../../docs/evidence/skill-routing-smoke-2026-10-01.json)保留四次完成的 Codex 尝试和四次 Claude 鉴权阻塞（`Not logged in`）。用户确认 10 月 2 日 Claude 通过前已经登录，不能据此归因为升级修复。Codex T3 此前约 271 秒才完成文件捕获，后次上限为 180 秒，不是受控的路由回归比较。

[2026-10-02 源码维护隔离探针](../../docs/evidence/claude-source-isolation-2026-10-02.json)复现了两个 Claude 全局语言模板的嵌套指令加载。排除对应路径后，这些加载消失，正向控制指令仍加载，虚构文件仍可读取；随后用最终排除配置复核了八个模板目录、正向控制文件及根维护者规则的读取。因此历史布局曾增加仅用于维护的 `.claude/settings.json`，排除八个声明的指令模板；此结果不验证本次改名后空配置的行为。不得将根维护配置复制到下游项目。直接加载 AGENTS 不触发 `InstructionsLoaded`，不能仅凭 hook 证明 AGENTS 的加载或排除行为。测试仍沿用用户级上下文。

上轮安装探针曾意外执行组合安装块中的用户级复制，将当时的中文公共模板覆盖到用户 `~/.claude/CLAUDE.md`。本轮识别了该偏离，原文件尚未从可验证备份恢复。当前安装探针隔离 HOME 和目标目录，解读继承上下文时保留这一限制；此处不保留个人标识或凭据。

用户随后确认没有原备份，并授权以本轮修订后的中文全局模板为准；已先备份当前文件，再更新用户级 `~/.claude/CLAUDE.md`，文件哈希与中文模板一致。这是采用新基线，不是恢复原内容；上述探针均发生在该更新之前。

2026-12-25，CLI `2.1.358` 下，维护者账户中的全部 16 个 RD Skill 以账户插件形式同步。每个位于 `~/.claude/plugins/synced/<account>/rd-*`，部分目录带 `~g2` 后缀，Skill 位于 `skills/<name>/`，市场为 `My Uploads`、类型为 `account_uploads`；会话列出的名称为 `rd-*:rd-*`。`~/.claude/skills/synced/<account>/` 下没有 RD Skill。上传方式没有记录，[插件加载文档](https://code.claude.com/docs/en/plugins/loading)也未说明哪些上传会成为插件。修复打包脚本前，`-Changed` 把 16 个全部报告为缺失；修复后报告 15 个一致、`rd-writing` 有变更，与尚未上传的源码修改相符。这是单个账户的本地状态，不是上传行为的通用规则。

## Cursor（退役支持，历史证据）

本节保留此前检查时的文档契约与布局，不构成当前支持或安装说明。

Cursor Rules、Skills 和 FAQ 官方文档已于 2026-09-16 重新核查；2026-09-11 观察到的本机 Windows 桌面版本为 `3.20.10`（system setup）：

- [Rules](https://cursor.com/docs/rules.md)：项目规则必须是 `.cursor/rules` 下的 `.mdc` 文件；规则系统会忽略普通 `.md` 文件。需要普通 Markdown 指令时，应使用 `AGENTS.md`。Cursor 支持嵌套 `AGENTS.md`，在处理其所在目录或后代目录中的文件时应用这些指令，将其与父级指令合并，并使更具体的指令优先。
- [Skills](https://cursor.com/docs/skills.md)：Agent Skills 是可版本化的能力包，可包含脚本、模板和参考资料。Cursor 会从 `.agents/skills/`、`.cursor/skills/`、`~/.agents/skills/` 和 `~/.cursor/skills/` 发现项目级和用户级 Skill，也会加载 `.claude/skills/`、`.codex/skills/`、`~/.claude/skills/` 和 `~/.codex/skills/`。官方文档没有定义多个根发现同名 Skill 时的优先级或去重行为。共享/Codex Skills 安装在 Agents 根中，再与 Cursor 适配包的 `.cursor/skills/` 组合时，即使未安装 Claude Code，也已经属于多来源安装。自 2026-10-01 起，共享、Claude Code 和 Cursor 的 `rd-delivery` 副本内容一致，均不再使用平台专用调用开关；同名定义的选择歧义仍然存在。
- [MCP](https://cursor.com/docs/mcp.md)：项目级 MCP 服务器通过 `.cursor/mcp.json` 配置，全局 MCP 服务器使用 `~/.cursor/mcp.json`。
- [Rules FAQ](https://cursor.com/help/customization/rules#how-does-claudemd-work-in-cursor)（2026-09-16 核查）：Cursor 读取 `CLAUDE.md` 的方式与 `AGENTS.md` 相同，且 `CLAUDE.md` 会始终应用于每个会话，不受任何 `alwaysApply` frontmatter 设置影响。因此组合 Claude Code 和 Cursor 适配包会再增加一个常驻指令文件和一个可发现 Skill 来源；详见历史源路径 `cursor/README.md`。

2026-09-16 的一次维护者会话报告：`codex/` 与 `zh-CN/codex/` 下四份可分发 `AGENTS.md` 模板，以及英文和中文 Cursor 的两份 `00-global-principles.mdc`，被同时列为生效指令。该历史记录中的六个文件合计 64,928 bytes，并包含互相冲突的语言指令。该结果属于单次会话运行观察，不是已独立复现的加载契约；官方嵌套 `AGENTS.md` 文档描述的是目录范围内应用。该历史观察没有已验证的隔离机制；本次改名的运行隔离结果须另行核验。应把该观察视为源仓库尚未解决的兼容性风险，不能据此断言每个 Cursor 会话都会加载全部六个文件，也不能断言根维护者文件一定能覆盖它们。

下表保留退役前适配布局；当前仓库已不提供 Cursor 安装入口。

| 历史适配面 | 历史仓库路径 | 当时公开发布姿态 |
|---|---|---|
| 英文规则 | `cursor/project/.cursor/rules/*.mdc` | Cursor 原生项目规则 |
| 英文 Skills | `cursor/project/.cursor/skills/rd-*/SKILL.md` | 与根目录 `skills/rd-*` 镜像 |
| 英文 MCP 示例 | `cursor/project/.cursor/mcp.example.json` | 仅示例；审查后复制为 `.cursor/mcp.json` |
| 中文规则 | `cursor/zh-CN/.cursor/rules/*.mdc` | Cursor 平台专用中文兼容包 |
| 中文 Skills | `cursor/zh-CN/.cursor/skills/rd-*/SKILL.md` | 与 `zh-CN/skills/rd-*` 镜像 |
| 中文 MCP 示例 | `cursor/zh-CN/.cursor/mcp.example.json` | 仅示例；审查后复制为 `.cursor/mcp.json` |

退役前仓库不直接发布活动 Cursor `.cursor/mcp.json`，也未在公开模板中依赖 `disabled` 或 `alwaysAllow` 等未确认的 Cursor MCP 字段。

## MCP 包

| MCP 服务器 | 包名 | 已测试版本 | registry 最新核查版本 | 公开配置默认值 |
|---|---|---:|---:|---|
| Context7 | `@upstash/context7-mcp` | `4.0.2` | `4.9.4` | Codex 示例禁用 |
| Tavily | `tavily-mcp` | `0.2.19` | `0.2.22` | 可选本地替代方式；主要示例使用 HTTP |
| Sequential Thinking | `@modelcontextprotocol/server-sequential-thinking` | `2025.12.18` | `2.2.0` | 公共最小示例省略 |
| Brave Search | `@brave/brave-search-mcp-server` | `2.0.82` | `2.2.0` | 公共最小示例省略 |
| Playwright MCP | `@playwright/mcp` | `0.0.75` | `0.0.86` | Codex 示例禁用 |
| Chrome DevTools MCP | `chrome-devtools-mcp` | `1.1.1` | `1.15.0` | Codex 示例禁用 |
| Augment Context Engine | `ace-tool-rs` | `0.1.16` | `0.1.16` | 公共最小示例省略 |

2026-10-12 的 v2.0.0 发布预检重新查询了 Codex、Claude Code 和上述七个 MCP 包的 registry 条目，并核对本机 CLI。八个 registry 值与先前记录一致；Sequential Thinking 的 `latest` 标签通过 registry `/latest` 与显式指定官方 registry 的 `npm view ... dist-tags` 均返回 `1.0.0`，先前快照记录的 `2026.8.31` 保留为历史。这里报告当前标签，不推断版本变化原因或升级顺序；该 server 仍未加入公共最小示例，也没有新增 MCP 运行验收。

Context7 `4.0.2` 已对照 [npm 包元数据](https://www.npmjs.com/package/@upstash/context7-mcp/v/4.0.2)和 2026-08-11 发布的 [GitHub 官方 Release](https://github.com/upstash/context7/releases/tag/%40upstash%2Fcontext7-mcp%404.0.2)核实。该包要求 Node.js `>=20.18.1`。在 Windows 与 Node.js `24.18.0` 环境中，包能够返回预期 CLI 版本与参数，完成 MCP 协议 `2025-06-18` 的 stdio `initialize` 交换，并通过 `tools/list` 返回 `resolve-library-id` 和 `query-docs`。

上述结果只构成包、静态配置和 stdio 协议层证据，不证明已完成 Context7 鉴权查询、Codex/Cursor/Claude Code 宿主端到端集成或业务/生产验收。达到更高证据层级前，不得作相应成功声明。

Codex 的 Context7 示例统一使用不带版本后缀的 `@upstash/context7-mcp`；其它 npm MCP 调用也不固定版本。表中的 `4.0.2` 仅为历史已测试基线，不代表下一次安装实际解析出的版本已经通过验证。启用前检查实际解析版本及运行要求；需要可复现安装的使用者应在自己的配置中固定已核验版本。其它 server 仍可按 `docs/mcp-routing.md` 路由，但应在存在已验证需求时逐项添加，不应把完整候选目录一次复制进配置。上表版本仍作为兼容性证据，发布前必须重新核查。

## 可选 Jev 试验

2026-09-21 在 Windows 下，通过 PowerShell 完成一条虚构预检，再通过 Python `3.13.12` 标准库完成 22 次评估请求；请求均发送至 `https://api.typesafe.ai/v1/systemone`，并返回 `jev-1.13.0`，没有安装 SDK。[试验报告](jev-pilot.md)记录 78 条局部判断、一条高置信度误报、确定性检查和有边界的 Codex 复核。这仅证明该试验的鉴权 API 调用，不证明原生 Skill 路由接入、已校准准确率、中文等效、未来服务/模型兼容或生产验收。Jev 是可选工具，不进入默认配置和仓库门禁。

## 发布规则

创建 tag 前：

1. 对每个 npm MCP 包运行 `npm view <package> version`；
2. 如果版本变化，更新 `registry latest`（注册表最新版本）列；
3. 只有重新验证后，才更新已测试版本；
4. 所有当前 Codex Context7 示例统一使用不带版本后缀的包名；`scripts/validate.ps1` 检查该策略及中英文历史版本记录一致性；
5. npm MCP 示例不固定版本，也不显式添加 `@latest` 后缀；安装时核对实际解析版本，不把 registry 最新版本等同于已测试版本；
6. 运行 `pwsh ./scripts/validate-release.ps1`，检测 Codex 官方 Schema 漂移，并使用版本匹配的已安装 CLI 严格加载示例；
7. 工具名或 API surface 有变化时，在 release notes（发布说明）中说明。
