# 用户级 Skills 使用指南

[English](../../docs/user-skills-guide.md) · [首次使用](#start) · [按任务选择](#choose) · [研发实例](#rd) · [画图与写作](#visual) · [专项工程工具](#engineering) · [联网研究](#web) · [技能管理](#manage) · [排查问题](#trouble)

**先想清楚这次希望拿到什么结果。** 要评审产品需求文档（PRD），把文档交给 `$rd-doc-review`。要判断代码有没有按这份 PRD 实现，指定变更范围后用 `$rd-code-review`。要知道产品实际运行时会怎样，指定待测版本，让 `$rd-test` 执行用例。三种工作都可以直接开始。

本指南按 2026-12-12 核对的 **35 个用户级 Skill** 编写。[本仓库](../README.md)提供 **16 个 RD Skill**，另外 **19 个**是独立维护、按需安装的工具。示例采用这套个人配置的使用约定。上游原版、插件副本和其他人的安装可能有所不同。下文的业务场景、项目路径、用例和测试结果均为示例。

<a id="start"></a>
## 1. 第一次使用，先试一个只读任务

用户级 Skill 可以跨项目使用。每个入口的 `SKILL.md` 说明适用场景和工作方法，还可能按需读取检查表、脚本和素材。客户端能找到某个 Skill，并不代表它有权写文件、上传资料、安装软件或操作账户。可参考 [Agent Skills 格式规范](https://agentskills.io/specification)和 [OpenAI 的 Skills 指南](https://learn.chatgpt.com/docs/build-skills)。

| 使用环境 | 从哪里确认来源 | 在消息开头输入 |
|---|---|---|
| Codex CLI 或 IDE 扩展 | 输入 `/skills` 或 `$` 查看。用户级目录为 `$HOME/.agents/skills/`。从当前工作目录到仓库根目录的各级目录也可能有项目副本。 | `$rd-test` |
| Claude Code 本地 | 在 `/skills` 里查看个人目录 `~/.claude/skills/` 或项目目录 `.claude/skills/` 下的入口。斜杠命令放在消息开头。 | `/rd-test` |
| Claude Code 从 claude.ai 账户同步 | 在 `/skills` 中确认账户来源。如果本地命令重名，用带命名空间的全名。同步副本从账户端管理。 | `/anthropic-skills:rd-test` |

使用 ChatGPT 桌面应用时，查看 Skills 选择器，可用时输入 `@` 选择。后文示例统一采用 Codex CLI 写法。在 Claude Code 中确认入口存在后，替换开头的调用名称即可。只在 Codex 安装，不能据此推断 Claude Code、Cowork 或远程会话也已可用。详见 [OpenAI 调用与发现机制](https://learn.chatgpt.com/docs/build-skills)和 [Claude Code 来源与同名处理](https://code.claude.com/docs/en/skills)。

**按当前客户端任选一条复制到对话框。** 这个练习无需项目代码、外部账户或文件。

```text
$rd-test 只设计用例。一次允许审核 1 至 5 条记录。覆盖 0、1、5、6 条，列出预期结果和状态。直接在对话里回答。
```

```text
/rd-test 只设计用例。一次允许审核 1 至 5 条记录。覆盖 0、1、5、6 条，列出预期结果和状态。直接在对话里回答。
```

```text
/anthropic-skills:rd-test 只设计用例。一次允许审核 1 至 5 条记录。覆盖 0、1、5、6 条，列出预期结果和状态。直接在对话里回答。
```

预期得到四个用例。0 条和 6 条应拒绝，1 条和 5 条应接受。因为只要求设计，四项都应标为**未运行**。另看客户端显示的选中来源或调用记录，单凭回答合理无法确认加载了哪个副本。

日常可以直接用自然语言说出需求，客户端可能根据描述选择 Skill。几个入口容易混淆，或者你希望指定方法时，建议显式点名。Codex 中配置了 `allow_implicit_invocation: false` 的入口需要显式调用，这套配置中的 `find-skills` 就是一个例子。

<a id="choose"></a>
## 2. 怎么写出可以验收的提示词

交代清楚**依据哪份输入、允许做什么、要交付什么、用什么证据判断完成**。把示例路径改成实际文件，也可以直接粘贴原文或指定版本。说明本次是否允许修改文件、运行程序。

```text
$rd-code-review 基于 HEAD 评审当前工作区，包含 src/review 下的新增文件。
以 docs/batch-prd.md 中已确认的 AC-2 为准，从重试按钮追到实际写入点。
只报告有依据的问题，给出文件与行号、触发条件、影响和回归用例。
只读，指出缺少的运行证据，不修复、不提交。
```

| 当前任务 | 从哪里开始 | 给下一步留下什么 |
|---|---|---|
| 产品需求或系统设计，要让用户完成什么操作 | `rd-requirement`。用户路径尚未确定时补 `rd-ui-ux` | 验收示例、页面状态 |
| 系统架构，能否实施、选什么方案 | `rd-feasibility` 判断可行性，`rd-solution` 选方案，`rd-design` 明确实现契约 | 约束、决策、接口行为 |
| 软件开发，现有系统要改哪里 | `rd-codebase` 查现状，`rd-dev-plan` 排顺序，条件明确后用 `rd-implement` | 受影响的调用方、变更、自测结果 |
| 评审与测试，现有材料能支持什么结论 | `rd-doc-review` 审文档，`rd-code-review` 审实现，`rd-test` 做测试或验收 | 有定位的发现，或特定版本上的观察结果 |
| 故障排查，为什么出错或变慢 | `rd-diagnose` 区分可能原因，已有可测瓶颈时用 `performance-optimization` | 复现步骤、区分原因的证据或待补观测 |
| 研究与写作，哪些结论可以公开发表 | `rd-research` 核实，`rd-writing` 成稿，`humanizer-zh` 润色已核验的中文终稿 | 主张与来源、润色后的语义复核 |

这些入口按需选择。已经确认的材料可以直接复用。需求清楚、只需改代码并自测时，用 `rd-implement` 就可以开始。

<a id="rd"></a>
## 3. 用一个功能看懂 16 个 RD Skill

假设操作员需要批量审核记录。**AC-1** 规定每次允许 1 至 5 条，其余数量必须在写入前拒绝。**AC-2** 规定只允许重试已确认失败的记录。超时后结果未知，须查询状态才能确定。以下提示词沿用这两条验收条件。换到新对话时，把条件和相应的输入文件一并提供。

### 决定做什么、值不值得做

| Skill 与输入 | 可以直接改写的提示词 | 拿到结果后检查什么 |
|---|---|---|
| [rd-requirement](../skills/rd-requirement/SKILL.md) · 访谈纪要 | `$rd-requirement 把这些纪要整理为 PRD，保留 AC-1、AC-2，指出谁能确认缺失的权限规则。` | 角色、范围外事项、优先级、可观察的验收条件。关键问题只有外部责任人能回答时，可要求生成定向确认问卷，暂不发送。 |
| [rd-research](../skills/rd-research/SKILL.md) · 存疑的行为 | `$rd-research 核查项目锁定版本的 SDK 默认是否会重试超时写入。对照官方文档、源码和本项目配置，逐条给出处。` | 版本、默认值与生效配置、反证、尚未验证的运行行为及核验方法。 |
| [rd-feasibility](../skills/rd-feasibility/SKILL.md) · 资源与期限 | `$rd-feasibility 两名开发人员能否在四周内试点？比较保留人工审核、有限试点和全面上线，标注估算。` | 成本假设、运行条件、风险，以及能衡量的继续或停止条件。 |
| [rd-solution](../skills/rd-solution/SKILL.md) · 候选架构 | `$rd-solution 比较同步完成和返回任务 ID 后查询状态两种方案。统一按时延、故障恢复、维护成本评估，形成决策草案。` | 取舍、最强反对理由、什么条件会改变推荐、迁移与退路。 |
| [rd-specification](../skills/rd-specification/SKILL.md) · 跨系统规则 | `$rd-specification 起草团队重试规范，给每条强制要求编号，列出验证方法和例外。` | 范围、术语、约束强度、可追踪性、草案状态。只有需要约束其他系统时，才有必要把单个功能规则上升为规范。 |

### 查清现状，设计并评审

| Skill 与输入 | 可以直接改写的提示词 | 拿到结果后检查什么 |
|---|---|---|
| [rd-codebase](../skills/rd-codebase/SKILL.md) · 存量仓库 | `$rd-codebase 只读追踪当前批量审核从页面到存储的路径，列出状态字段的使用方和源码位置。` | 当前版本、路径是否启用、受影响的读取方，以及静态检查的局限。 |
| [rd-ui-ux](../skills/rd-ui-ux/SKILL.md) · 用户任务与现有界面 | `$rd-ui-ux 设计成功、失败、未知三类结果的面板。说明键盘焦点、重试条件、窄屏布局和错误恢复。` | 状态表、文案、操作顺序、后续真机或浏览器需要观察的行为。 |
| [rd-design](../skills/rd-design/SKILL.md) · 选定的方案 | `$rd-design 按已选的任务查询方案写软件设计文档（SDD），定义状态迁移、记录标识、重复提交及旧客户端行为。` | 接口、数据归属、权限、并发、故障恢复和可测试的示例。 |
| [rd-doc-review](../skills/rd-doc-review/SKILL.md) · PRD 与 SDD | `$rd-doc-review 按 AC-2 独立评审两份草稿。“全部重试”会不会包含未知记录？只返回评审发现。` | 章节位置、依据、严重度、影响、修改建议和复审条件。 |

### 拆任务、写代码、验证结果

| Skill 与输入 | 可以直接改写的提示词 | 拿到结果后检查什么 |
|---|---|---|
| [rd-dev-plan](../skills/rd-dev-plan/SKILL.md) · 已确认设计 | `$rd-dev-plan 拆成可验证的任务，指出前后端何时能并行、何时必须联调。只交计划。` | 依赖、共用样例数据、完成条件、集成顺序。 |
| [rd-implement](../skills/rd-implement/SKILL.md) · 明确的改动 | `$rd-implement 在当前项目落实 AC-2。先从公开接口复现错误重试，做最小修复并运行相关测试，不提交。` | 修复前观察、变更后的行为、自测、未覆盖情况和实际差异。若未能复现，明确说明。 |
| [rd-code-review](../skills/rd-code-review/SKILL.md) · 指定代码变更 | `$rd-code-review 按 AC-2 评审这份补丁，检查界面、直接调用 API 和旧客户端三条路径。只读。` | 有代码位置和触发条件的回归问题。允许零发现。作者自查要标明身份。 |
| [rd-test](../skills/rd-test/SKILL.md) · 目标版本或测试计划 | `$rd-test 在提供的本地测试版本上用合成数据执行 AC-1、AC-2，覆盖 API 和键盘操作，报告预期、实际和证据。` | 按需覆盖单元、契约、集成或用户路径。报告中保留受阻和未运行的用例。 |
| [rd-diagnose](../skills/rd-diagnose/SKILL.md) · 失败现场 | `$rd-diagnose 根据提供的调用记录，区分超时后重复写入是二次点击、客户端重试还是后台任务重放造成的。不做真实写入或修复。` | 最小复现、排除其他解释的证据和下一项关键检查。结果未知的写入先查状态或对账，再考虑重试。 |

**跟一条记录走完评审和测试。** 假设 A 成功，B 失败，C 超时。页面应只允许重试 B。设计文档如果允许重试 C，应作为文档问题提出。补丁如果确实会把 B、C 一起发送，应给出对应的代码路径。测试时还要捕获实际重试请求并检查最终状态。仅看按钮变灰，无法判断 API 是否也遵守 AC-2。

| 示例用例 | 观察 | 状态 |
|---|---|---|
| AC-1，6 条记录 | 测试版本拒绝请求，写入日志为空 | 通过 |
| AC-2，混合结果 | 捕获的重试请求包含 B、C | 失败 |
| AC-2，键盘操作 | 已要求执行，缺少必要的浏览器环境 | 受阻 |
| AC-1，空列表 | 仅完成用例设计 | 未运行 |

需要修复并复测时，保留首次失败证据，标出修复版本，另记复测结果。复测通过的结论只适用于复测对应的版本。详见[贯穿示例与命名取舍](rd-engineering.md)。

### 说明结论，或组织跨阶段交付

- [rd-writing](../skills/rd-writing/SKILL.md) 适合面向具体读者成稿。`$rd-writing 把测试报告整理为给运维负责人的一页决策简报，区分观察结果、剩余风险和待定的上线决策。` 逐项核对数字，明确读者看完后需要决定什么。
- [rd-delivery](../skills/rd-delivery/SKILL.md) 仅在明确要求编排时使用。`$rd-delivery 跨会话协调 PRD、SDD、实现与验收，维护一份索引，列出负责人、权威路径、依赖、阶段验证证据和待决项。部署前停止。` 索引指向原始材料，记录阶段状态本身不产生批准效力。

<a id="visual"></a>
## 4. 给文档配图、试做原型、润色中文文章

### archify · 在文档中表达设计

需要画图时，直接说要哪张图，或在已确定的文档大纲里列明。画目标架构要提供已确认的设计。画现状架构要指定代码版本，要求标出源码位置。如果文档与代码有出入，分别标明。可参考 [Archify 的交付模式与更新说明](https://github.com/tt-a1i/archify)。

| 读者想看清什么 | 选哪种图 |
|---|---|
| 组件和系统边界 / 流程步骤与条件分支 | `architecture` 架构图 / `workflow` 流程图 |
| 参与方按什么顺序调用 / 一条记录怎样改变状态 | `sequence` 时序图 / `lifecycle` 生命周期图 |
| 数据从哪里来到哪里去 / 实体的键和关系基数 | `dataflow` 数据流图 / `erd` 实体关系图 |
| 类型之间的关系 / 每个节点只有一个父节点的层级 | `class` 类图 / `tree` 树形图 |
| 事件发生的时间点 / 各执行阶段的耗时与重叠 | `timeline` 时间线 / `waterfall` 瀑布图 |

```text
$archify 根据 docs/batch-design.md 中已确认的状态表画 lifecycle 图。
画清楚“超时 → 结果未知 → 查询状态”，只有已确认失败的记录可以重试。
输出 docs/figures/batch.html 和 docs/figures/batch.svg，临时输入放 .tmp/local/。
仅用已有工具离线生成，不下载、不安装、不更新。
分别报告版本通道、校验、交付、严格检查和浏览器观察结果。
```

先看 `skill-release.json` 确认安装通道。离线生成时，可为当前进程设置 `ARCHIFY_UPDATE_CHECK_DISABLED=1` 关闭更新检查，避开需要下载依赖的适配器。以上原生图的 `finalize` 需要 Chrome 或 Chromium 才能完成 `browser-check`，导出 SVG 也需要浏览器。即使已有 HTML，这两步仍可能失败。再按文档实际显示宽度检查 SVG，沿箭头逐条比对状态表和标注。浏览器检查和人工读图分别记录，未做的明确标出。

### prototype · 验证一个尚未决定的交互问题

`$prototype 在页面临时副本里比较三种批量结果分组方式，使用同一组合成数据，提供方案切换。保存到 .tmp/local/prototypes/batch/，标记 PROTOTYPE，给出启动方式和观察结果。`

如果要验证逻辑，可以指定生成一份独立 HTML，让每次正常、非法、临界操作后都显示当前状态。优先在内存中保存数据，保持生产模块不变。把试出来的行为交给 `rd-ui-ux` 或 `rd-design` 记录。[原型](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)能演示一种做法，进入生产实现仍需相应授权和测试。

### humanizer-zh · 给已核验的中文文章去掉生硬表达

先用 `rd-writing` 确定事实、引用、论证和结论，再提供终稿与读者信息。这里采用的个人约定把[上游润色方法](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md)限定在准备发表的中文文章上。

```text
$humanizer-zh 只润色所附中文终稿，面向工程师发表。删掉重复表达和空泛宣传，保留作者语气。
锁定数字、日期、版本、引用链接、动作主体、否定词、限定条件、因果强度和结论。
不确定能否保持原意的句子保留原文，另作说明。返回完整中文正文，不写回文件。
```

对照原文逐句复核。例如，把“试点中观察到”写成“生产环境已证明”，就改变了证据强度，必须恢复原有限定。英文文章、需求、可研、方案、设计、标准、合同、验收指标、评审发现、命令、代码、配置和日志均排除在这个流程之外。

<a id="engineering"></a>
## 5. 专项工程工具何时值得用

| Skill | 提示词示例 | 要保留的证据 |
|---|---|---|
| `performance-optimization` | `$performance-optimization 用给定的本地数据测量已定位的慢查询。同等负载下只改一个索引，对比基线，报告第 95 百分位延迟（p95）与写入代价。` | 同一数据、环境、预热方式和多轮测量，保留波动与代价。只有“感觉慢”的线索时，先用 `rd-diagnose`。 |
| `security-and-hardening` | `$security-and-hardening 只读检查本次补丁的导出权限边界。追踪谁能提供对象 ID，提出最小控制措施和反向测试。` | 信任边界、受影响路径、已有控制、剩余风险和验证方法。范围限定在指定组件。 |
| `typesafe-ai` | `$typesafe-ai 用合成工单设计 Jev 分流原型。列出有明确返回类型的问题、无匹配处理和标注样本。可查官方文档，不调用真实 Jev 推理接口。` | 最小输入、歧义样例、人工复核和服务失败处理，授权与实际动作由应用代码控制。 |
| `wizard` | `$wizard 为人工操作编写 tools/setup.sh 草稿，写清菜单、每个值的来源、去向和保密要求。只用假值测试，附 Git Bash 操作和恢复步骤。` | 先看各阶段，核对脚本语法、dotenv 文件读写往返和跳过项。真实写入前确认账户、仓库及环境。 |

在 [TypeSafe 的问题类型](https://docs.typesafe.ai/primitives)中，`Choice` 选类别，`Noul` 估计答案为“是”的概率，`Score` 评估有顺序的等级。如果可能没有匹配项，可以另设一道“是否存在合适类别”的判断题。[概率分布](https://docs.typesafe.ai/confidence)很集中时也可能判断错误，参见[本仓库的 Jev 试验](jev-pilot.md)。

使用[人工配置向导](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)时，让操作者直接录入秘密值。先用 `bash -n tools/setup.sh` 检查草稿语法，再用真实配置读取器和假值验证空格、引号、`#` 等能否正确读回。写入失败后先核对目标和备份，再决定是否重试。验证结果时避免显示秘密值。

<a id="web"></a>
## 6. 六个 Tavily Skill 怎么选

需要把外部证据和本地行为放在一起作工程判断时，选 `rd-research`。已经明确需要从网上拿到哪类信息时，按下表选用 [Tavily 工作流](https://github.com/tavily-ai/skills#workflow)。先确认当前入口实际能调用的工具、认证和额度。对外查询只使用公开或脱敏材料，排除私有文件、凭据和内部网址。

| 手头有什么 | 提示词示例 | 怎么判断结果可用 |
|---|---|---|
| 一个事实或网页 | `$tavily-search 查这个公开 SDK 的最低运行环境要求，阅读官方安装页，列出版本、网址和核对日期。` | 找页面用 Search，已知网址读正文用 Extract，找站内页面用 Map，多页才限定范围用 Crawl。核实原文。 |
| 多来源比较问题 | `$tavily-research 比较三款公开 SDK 的维护情况、平台支持和退出成本。逐项引用一手资料，标出冲突证据。` | 看每个子问题的证据覆盖、资料日期和缺口，由当前助手综合成报告。 |
| 已有名单或表格 | `$tavily-entity 给这三家公开供应商补官网和总部。保留原行号，每个字段附来源，同名无法区分时留空。` | 至少用两个标识确认身份，保留原有行。这套配置中处理超过 25 行的批次前先确认。 |
| 想找一批新对象 | `$tavily-list 找最多十个支持离线导出 SVG 的开源画图工具，列仓库、许可和导出证据，按仓库去重。` | 看纳入条件和重复项，清单只代表本轮检索范围。 |
| 需要持续跟踪变化 | `$tavily-monitor 按每周检查的频率，为下面两个公开更新日志网址建立基线。只关注版本变化，保存监控定义和快照，先不设定时任务。` | 核对 `monitor.md` 和 `snapshot.json`。要自动运行，还需调度器和任务已注册的证据。 |
| 应用里要调用 Tavily | `$tavily-sdk 按项目锁定的 Python SDK 版本写搜索与正文提取示例。保留来源，处理部分失败和超时，使用样例数据测试。` | 核对实际 SDK 接口。托管的 [Research API](https://docs.tavily.com/documentation/api-reference/endpoint/research) 可能先返回 `request_id`，此时报告仍在生成。 |

监控主题时比较新增的网址。监控固定页面时比较提取的正文，再核对变化片段。[Search API](https://docs.tavily.com/documentation/api-reference/endpoint/search#body-max-age-hours) 的 `max_age_hours` 限制缓存抓取时间，文章发布日期需要另查。先确认实际工具是否暴露该参数。抓取失败时保留上一次有效快照，本轮标为未完成。

<a id="manage"></a>
## 7. 管理工作环境，交接下一次会话

| Skill | 提示词示例 | 预期边界 |
|---|---|---|
| `codex-context-audit` | `$codex-context-audit 查明为什么这个项目能看到两个同名 Skill。只读检查生效指令和元数据，不读取会话正文。` | 把已确认的路径、冲突与可能的能力重叠分开。 |
| `codex-skill-governance` | `$codex-skill-governance 对比已安装、已启用和可见的用户级 Skill，估算近 30 天使用情况。只做预演，给出恢复办法。` | 使用量属于估算。变更前明确批准目标并备份，变更后核对可见性。 |
| `find-skills` | `$find-skills 为偶发失败的 UI 测试找最多三个候选，与 rd-test、rd-diagnose 对比，列出来源、增量和依赖，不安装。` | 先查现有能力。采用[目录候选](https://github.com/vercel-labs/skills)前查看源码版本、许可、脚本和权限。 |
| `writing-for-agents` | `$writing-for-agents 给这个工作流起草一段更短的 AGENTS.md 指令。保留触发条件和完成检查，细节用链接引用。只给建议稿。` | 常用指令保留必要信息，具体方法放到可以找到的参考文件中。 |
| `skill-maintenance-review` | `$skill-maintenance-review 在分享前检查这个 Skill 目录和翻译版，核对链接、脚本、权限、正反例。只给评审发现。` | 位置、严重度、证据、修复建议、未测试范围。发布另行处理。 |
| `codex-handoff` | `$codex-handoff 在对话里写精简交接，保留范围、已获授权、改动文件、失败检查、恢复风险和下一步可以安全做的事。` | 指向权威文件，省略秘密和聊天记录，不自动新建任务。 |

在新会话中粘贴交接说明，重新打开所指文件并核对工作区。明确要求跨阶段管理负责人和验收条件时，维护 `rd-delivery` 索引，后续会话直接引用。

<a id="trouble"></a>
## 8. 找不到、调错或结果不可信时怎么查

**在 Windows 清点个人目录。** 下列 PowerShell 命令只查看直接子目录中是否存在入口文件，统计范围不含项目、内置和插件目录。

```powershell
Get-ChildItem -LiteralPath (Join-Path $HOME '.agents/skills') -Directory |
    Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') -PathType Leaf } |
    Sort-Object Name |
    Select-Object -ExpandProperty Name
```

**核对 RD 副本是否与源码一致。** 在本仓库根目录执行，按已安装语言选择 `zh-CN` 或 `en`。此只读命令默认检查 `$HOME/.agents/skills` 下的 16 个受管目录。若 Claude Code 本地也安装了完整一套，可在命令后追加 `-DestinationRoot (Join-Path $HOME '.claude/skills')`。项目级安装则传入实际的 Skill 根目录。账户同步和客户端发现仍须另行核实。

```powershell
pwsh -NoProfile -File ./scripts/install-rd-skills.ps1 -Language zh-CN -CheckOnly
```

| 症状 | 下一步 |
|---|---|
| 目录存在，列表里却没有 | 检查 `SKILL.md` 开头的元数据、启用状态、项目范围和客户端选择器。变更后刷新会话。按目标客户端查[安装说明](installation.md)。 |
| 同名入口出现两次 | 分清项目、个人、插件和同步来源。Codex 可能同时显示两份。Claude Code 需要时用同步全名。确认来源前保留可用副本。 |
| 旧提示词找不到对应入口 | 文档评审用 `rd-doc-review`，代码评审用 `rd-code-review`。功能验收和其他软件测试统一用 `rd-test`。参见[旧名称迁移](installation.md#migrate-from-rd-review)。 |
| 以前单独使用的方法找不到了 | 测试驱动开发或保持行为的简化重构，在 `rd-implement` 中明确提出。查缺陷用 `rd-diagnose`，向干系人确认需求用 `rd-requirement`。 |
| 已选中 Skill，工具却失败 | 记录缺少的前提、受影响步骤和仍可完成的部分。生成了脚本、测试计划或监控定义，只能说明准备工作进展。 |
| 回答声称成功，却没有证据 | 要求给出目标版本、实际动作、预期与观察结果、证据位置，以及还没有验证的内容。 |

更多调用方式见 [Codex 提示词](../codex/examples/PROMPTS.md)和 [Claude 提示词](../claude/examples/PROMPTS.md)。文件核对与客户端运行的证据差异见[兼容性记录](compatibility.md)。
