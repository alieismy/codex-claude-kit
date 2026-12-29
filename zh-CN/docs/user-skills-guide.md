# Codex 与 Claude Code 用户级 Skills 使用指南 · 按角色和场景选用

[English](../../docs/user-skills-guide.md) · [首次使用](#start) · [按角色查找](#roles) · [编写提示词](#choose) · [组合场景](#routes) · [研发实例](#rd) · [画图与写作](#visual) · [专项工程工具](#engineering) · [联网研究](#web) · [技能管理](#manage) · [排查问题](#trouble)

**先想清楚这次希望拿到什么结果。** 要评审产品需求文档（PRD），把文档交给 `$rd-doc-review`。要判断代码有没有按这份 PRD 实现，指定变更范围后用 `$rd-code-review`。要知道产品实际运行时会怎样，指定待测版本，让 `$rd-test` 执行用例。三种工作都可以直接开始。

本指南按 2026-12-12 核对的 **35 个用户级 Skill** 编写。[本仓库](../README.md)提供 **16 个 RD 专业工作流**，另外 **19 个专项及辅助工具**独立维护，按需安装。示例采用这套个人配置的使用约定。上游原版、插件副本和其他人的安装可能有所不同。下文的业务场景、项目路径、用例和测试结果均为示例。

[按角色查找](#roles)，选中眼下要解决的问题，复制对应的提示词。每个条目标题中的 **English** 都能直达英文对照。提示词粘贴到客户端对话框，只有标为 PowerShell 的代码块才是终端命令。

<a id="start"></a>
## 1. 第一次使用，先试一个只读任务

用户级 Skill 可以跨项目使用。每个入口的 `SKILL.md` 说明适用场景和工作方法，还可能按需读取检查表、脚本和素材。客户端能找到某个 Skill，并不代表它有权写文件、上传资料、安装软件或操作账户。可参考 [Agent Skills 格式规范](https://agentskills.io/specification)和 [OpenAI 的 Skills 指南](https://learn.chatgpt.com/docs/build-skills)。

| 使用环境 | 从哪里确认来源 | 在消息开头输入 |
|---|---|---|
| Codex CLI 或 IDE 扩展 | 输入 `/skills` 或 `$` 查看。用户级目录为 `$HOME/.agents/skills/`。从当前工作目录到仓库根目录的各级目录也可能有项目副本。 | `$rd-test` |
| Claude Code 本地 | 在 `/skills` 里查看个人目录 `~/.claude/skills/` 或项目目录 `.claude/skills/` 下的入口。斜杠命令放在消息开头。 | `/rd-test` |
| Claude Code 从 claude.ai 账户同步 | 在 `/skills` 中确认账户来源。如果本地命令重名，用带命名空间的全名。同步副本从账户端管理。 | `/anthropic-skills:rd-test`；账户插件为 `/rd-test:rd-test` |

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

日常可以直接用自然语言说出需求，客户端可能根据描述选择 Skill。几个入口容易混淆，或者你希望指定方法时，建议显式点名。Codex 中配置了 `allow_implicit_invocation: false` 的入口需要显式调用，例如这套配置中的 `find-skills`。如果列表里没有相应入口，先[检查客户端能否发现它](#trouble)。

<a id="choose"></a>
## 2. 按角色选工具，写出可以验收的提示词

交代清楚**依据哪份输入、允许做什么、要交付什么、用什么证据判断完成**。把示例路径改成实际文件，也可以直接粘贴原文或指定版本。说明本次是否允许修改文件、运行程序。

```text
$rd-code-review 基于 HEAD 评审当前工作区，包含 src/review 下的新增文件。
以 docs/batch-prd.md 中已确认的 AC-2 为准，从重试按钮追到实际写入点。
只报告有依据的问题，给出文件与行号、触发条件、影响和回归用例。
只读，指出缺少的运行证据，不修复、不提交。
```

发送前，换成实际路径，确认输入材料可用，删掉本次未授权的动作。只需要建议时可以加上“只在对话中返回草稿，不写文件，不调用外部服务”。要求实际执行时，写清允许操作的环境和数据。提示词中不要放凭据或个人记录。

<a id="roles"></a>
### 按角色查找

一人兼任多个角色时，按当前任务选择。点击表中的名称即可查看对应的提示词和验收方法，已有上游成果时可以直接从下一项工作开始。

| 角色 | 眼下要解决的问题 | 按预期结果选入口 |
|---|---|---|
| 产品经理、业务分析师 | 需求边界是什么，是否值得试点 | 用 [rd-requirement](#rd-requirement) 编写 PRD，用 [rd-feasibility](#rd-feasibility) 判断试点可行性。 |
| 系统架构师、系统设计师 | 选哪条技术路径，选定后如何落到接口 | 用 [rd-solution](#rd-solution) 比较方案，用 [rd-design](#rd-design) 约定实现细节，用 [archify](#archify) 画图。 |
| 交互设计师 | 操作员会看到什么，下一步能做什么 | 用 [rd-ui-ux](#rd-ui-ux) 设计界面和交互，用 [prototype](#prototype) 试用不同布局。 |
| 技术负责人、软件工程师 | 现有系统怎么工作，改哪里，先做哪一步 | 用 [rd-codebase](#rd-codebase) 追踪影响，用 [rd-dev-plan](#rd-dev-plan) 拆任务，用 [rd-implement](#rd-implement) 实现并自测。 |
| 评审人、测试工程师 | 变更是否符合需求 | 用 [rd-doc-review](#rd-doc-review) 审文档，用 [rd-code-review](#rd-code-review) 审补丁，用 [rd-test](#rd-test) 验证软件行为。 |
| 运维、性能或安全工程师 | 为什么出错，改动有多大收益，权限控制是否有效 | 用 [rd-diagnose](#rd-diagnose) 定位原因，用 [performance-optimization](#performance-optimization) 对比实测数据，用 [security-and-hardening](#security-and-hardening) 检查安全控制。 |
| 技术研究员、标准编制人员、技术作者 | 核实依据、制定条款或向读者解释决策 | 用 [rd-research](#rd-research) 核实主张，用 [rd-specification](#rd-specification) 起草规范，用 [rd-writing](#rd-writing) 写简报或指南，或[润色已核验的中文文章](#chinese-editing)。 |
| 资料研究员 | 找公开资料，比较来源，跟踪更新 | 用 [tavily-search](#tavily-search) 查单个事实，用 [tavily-research](#tavily-research) 综合多方证据，用 [tavily-monitor](#tavily-monitor) 跟踪变化。 |
| 数据分析师 | 补全已有名单，或发现新对象 | 用 [tavily-entity](#tavily-entity) 补字段，用 [tavily-list](#tavily-list) 按条件找候选。 |
| 应用开发、平台工程师 | 接入检索服务、给请求分类、引导人工配置 | 用 [tavily-sdk](#tavily-sdk) 开发检索功能，用 [typesafe-ai](#typesafe-ai) 设计带类型的判断，用 [wizard](#wizard) 编写配置向导。 |
| Codex 用户、环境管理员 | 解释意外指令、管理可见性或查找缺失能力 | 用 [codex-context-audit](#codex-context-audit) 查上下文，用 [codex-skill-governance](#codex-skill-governance) 预演配置变更，用 [find-skills](#find-skills) 比较候选。 |
| Skill 作者、维护者 | 写指令，或检查即将分发的包 | 用 [writing-for-agents](#writing-for-agents) 起草指令，用 [skill-maintenance-review](#skill-maintenance-review) 审查目录和资源。 |
| 交付负责人、交接人 | 协调各阶段，或让下一次会话接上工作 | 用 [rd-delivery](#rd-delivery) 管理明确要求的阶段门禁，用 [codex-handoff](#codex-handoff) 写续接说明。 |

<a id="routes"></a>
### 三个跨角色的使用场景

1. **“下个月能试点吗？”** 把当前人工流程、人力和决策日期交给架构师，用 [rd-feasibility](#rd-feasibility) 评估。若唯一疑点是写入超时后能否恢复，先安排验证。立项会只需试点建议，接口细节可以留到决策后再写。
2. **“为什么点一次重试发出了两条记录？”** 保留版本、三条记录的初始状态和实际发出的 ID。原因不明时用 [rd-diagnose](#rd-diagnose)。修复已获授权时，把失败用例交给 [rd-implement](#rd-implement)，再把修复版本交给 [rd-test](#rd-test)，两次观察分别保留。[查看交接示例](#handoff-example)。
3. **“哪些画图工具能离线使用？”** 用 [tavily-list](#tavily-list) 找候选。已有厂商名单、只需核对身份时用 [tavily-entity](#tavily-entity)。把候选和目标环境交给 [rd-research](#rd-research)。证据齐备后再用 [rd-writing](#rd-writing) 写决策简报。对操作员承诺能离线导出之前，还需要本地实测。

改动要求已明确，只需写代码并自测时，直接用 [rd-implement](#rd-implement)。只做方案比较时，证据足以支持当下决策即可结束。无需依次运行全部 16 个工作流。

<a id="rd"></a>
## 3. 用一个功能看懂 16 个 RD Skill

假设操作员需要批量审核记录，功能有两条验收条件（AC）。**AC-1** 规定首次提交时允许 1 至 5 条，其余数量必须在写入前拒绝。**AC-2** 规定只允许重试已确认失败的记录，界面只能发出符合条件的 ID。超时后结果未知，须查询状态才能确定。以下提示词沿用这两条验收条件。换到新对话时，把条件和相应的输入文件一并提供。

下文的“混合结果”都采用这组**合成数据**。重试会再次尝试写入，查询状态只读取当前结果。

| 记录 | 首次观察 | 允许的下一步 |
|---|---|---|
| A | 已确认成功 | 保持不变 |
| B | 已确认失败 | 允许重试 |
| C | 超时，结果未知 | 查询状态。后续只有确认失败，才能重试。 |

**还有一个待决问题。** 旧客户端如果绕过界面直接提交 B 和 C，服务端不得在 C 状态未知时重试 C。至于是整批拒绝，还是只处理 B，由产品负责人决定。测试可以先验证这两种策略都要满足的约束，暂不判定 B 的处理结果。

15 个专业工作流可以独立使用。例如，架构已定时可直接进入[详细设计](#rd-design)。第 16 个工作流负责[交付编排](#rd-delivery)，只在明确要求时使用。点击各条目标题中的 RD 名称可查看对应的工作流原文。

### 决定做什么、值不值得做

<a id="rd-requirement"></a>
#### [rd-requirement](../skills/rd-requirement/SKILL.md) · 把访谈原话写成可验收的需求 · [English](../../docs/user-skills-guide.md#rd-requirement)

```text
$rd-requirement 请在对话中起草 PRD。操作员说“没处理完的都重试”。
AC-1 规定首次提交 1 至 5 条，数量超出范围时在写入前拒绝整批。
AC-2 只允许重试已确认失败的记录。假设 A 成功、B 失败、C 超时（结果未知）。
列出范围、优先级和验收示例，写清界面应当提交哪些 ID。
留下两个待决问题。谁可以重试他人提交的批次？旧客户端提交 B、C 时，接口应整批拒绝还是只处理 B？
问题只拟稿，不发送。
```

看 PRD 有没有把操作员的目标与按钮设计分开，列明优先级、排除项和待决事项。在这组混合结果中，只有 B 符合重试条件。要判断能否节省时间，可以先测量当前流程，再与试点结果对比。

<a id="rd-research"></a>
#### [rd-research](../skills/rd-research/SKILL.md) · 核实客户端是否会自动重试 · [English](../../docs/user-skills-guide.md#rd-research)

```text
$rd-research 根据所附依赖锁文件、客户端初始化代码和脱敏调用记录，核实这个版本的软件开发工具包（SDK）
是否可能在用户没有再次点击时，自动重发已经超时的写入请求。核对对应版本的官方文档和源码。
每项结论给出版本、出处、反证和置信度。私有材料只在本地查看，不调用业务接口。
仍有疑点时，说明再观察到什么就能判断。
```

分别检查库的默认行为、应用覆盖的设置和实际发出的请求。源码中存在重试分支只说明有这种可能。要证实重复发送，需把同一笔业务与多次发送记录关联起来。

<a id="rd-feasibility"></a>
#### [rd-feasibility](../skills/rd-feasibility/SKILL.md) · 判断试点是否值得投入 · [English](../../docs/user-skills-guide.md#rd-feasibility)

```text
$rd-feasibility 有两名开发人员、四周时间。根据所附工作量和人员安排，评估能否在一个团队试点批量审核。
用相同口径比较继续人工审核、小范围试点和全面上线，覆盖开发工作量、服务容量、恢复能力和支持成本。
说明估算依据，给出建议、置信度、缺少的证据，以及可衡量的继续或停止条件。
```

“证据不足”可以是合理结论。例如，恢复耗时未知时，提出一次计时演练，并指出由谁决定耗时上限。试点建议和全面上线承诺要分开。

<a id="rd-solution"></a>
#### [rd-solution](../skills/rd-solution/SKILL.md) · 选择超时后的恢复方案 · [English](../../docs/user-skills-guide.md#rd-solution)

```text
$rd-solution 依据已批准的 PRD 和延迟预算，比较两种方案。第一种同步返回，超时后允许查询。
第二种持久化任务，客户端按任务 ID 轮询。以人工审核作为现状基线。
比较用户等待时间、重复写入防范、权限、运维、迁移和回退成本。
推荐目标架构，列出最强的反对理由和足以改变推荐的条件。决策标为提议，不写代码、不部署。
```

两种方案都要说明响应丢失后，操作员还能对 C 做什么。检查谁负责维护最终结果、跨系统边界传递哪些信息，以及试点能验证什么。方案获确认后可交给 [rd-design](#rd-design)。

<a id="rd-specification"></a>
#### [rd-specification](../skills/rd-specification/SKILL.md) · 为多个服务起草统一条款 · [English](../../docs/user-skills-guide.md#rd-specification)

```text
$rd-specification 依据所附内部政策和术语表，为批量写入服务起草内部重试规范。
保留条款编号 R-7，定义“已确认失败”和“结果未知”，写清义务主体、禁止行为、
允许的例外及符合性验证方法。标出尚无上位依据的拟议义务。
交付条款对照表和一个说明性示例。
```

把 R-7 用在 C 上，两名评审人应能独立判断是否允许再次写入。保留上位依据和草案状态，区分规范性条款与说明性示例。只适用于一个功能的行为可以留在 PRD 中。

### 查清现状，设计并评审

<a id="rd-codebase"></a>
#### [rd-codebase](../skills/rd-codebase/SKILL.md) · 先追踪现有行为，再估计改动影响 · [English](../../docs/user-skills-guide.md#rd-codebase)

```text
$rd-codebase 只读检查当前代码，包含未提交改动。从批量审核页面追到请求提交、后台任务和持久化。
查找哪些模块写入状态，哪些模块读取状态，覆盖旧客户端和导出功能。给出文件路径和代码符号。
哪些读取方只认识两种状态？返回现状说明和影响清单，区分配置允许的路径与实际观察到的行为。
```

从每个使用状态的模块向上追踪，能否找到它收到的值？若只在源码里看到了功能开关，运行时是否会走到这条路径仍待确认。拟新增的状态应放在影响分析中。

<a id="rd-ui-ux"></a>
#### [rd-ui-ux](../skills/rd-ui-ux/SKILL.md) · 让操作员知道下一步能做什么 · [English](../../docs/user-skills-guide.md#rd-ui-ux)

```text
$rd-ui-ux 沿用所附组件库，为操作员设计批量审核结果面板。
A 成功、B 失败、C 超时。只有 B 可以重试，C 可再次查询。
给出宽屏和窄屏布局、按钮文案、键盘焦点顺序、读屏反馈、禁用状态和查询失败后的恢复方式。
保留用户输入，交付状态表，不写代码。
```

逐个状态检查触发条件、可见反馈、可用操作与恢复路径。可以追问“B 重试成功后，按钮消失了，焦点落在哪里？”要比较布局可用 [prototype](#prototype)，要验收已实现的交互可用 [rd-test](#rd-test)。

<a id="rd-design"></a>
#### [rd-design](../skills/rd-design/SKILL.md) · 细化已选定的接口和状态变化 · [English](../../docs/user-skills-guide.md#rd-design)

```text
$rd-design 已批准的 PRD 和架构决策选用持久化任务 ID，并允许逐条查询结果。
为 AC-2 起草软件详细设计文档（SDD）。定义记录标识、状态归属、权限、请求和响应样例、
并发冲突、重复提交及错误处理。覆盖超时后迟到的成功响应、旧客户端、迁移和回退。
每项契约关联到需求和一项可观察的检查，缺失的业务规则列为待决。
```

让 C 依次经历“结果未知 → 迟到的成功响应 → 旧客户端请求重试”。设计应说明以哪个状态为准、在哪里拒绝写入、调用方会收到什么。架构还未选定时，先用 [rd-solution](#rd-solution) 比较路径。

<a id="rd-doc-review"></a>
#### [rd-doc-review](../skills/rd-doc-review/SKILL.md) · 判断设计能否进入实现 · [English](../../docs/user-skills-guide.md#rd-doc-review)

```text
$rd-doc-review 依据已批准的 PRD，独立评审所附 SDD 和界面说明。
AC-2 只允许重试已确认失败的记录。“全部重试”是否会包含结果未知的记录？
分别检查与上游需求是否一致、文档内部是否自洽。先列发现，给出章节、依据、影响、严重度理由和整改建议。
最后给出评审结论和复审条件。不改写草稿，不代替负责人批准。
```

只看按钮名称可能无法判断是否冲突，还需核对操作定义与状态表。认定某项遗漏之前，先读完相关章节。若同一批材料还包含代码补丁，评审补丁时用 [rd-code-review](#rd-code-review)。

### 拆任务、写代码、验证结果

<a id="rd-dev-plan"></a>
#### [rd-dev-plan](../skills/rd-dev-plan/SKILL.md) · 给两名工程师安排可以开工的任务 · [English](../../docs/user-skills-guide.md#rd-dev-plan)

```text
$rd-dev-plan 依据已确认的 SDD 为 AC-2 拆分任务。旧客户端必须继续可用。
逐项说明可观察的结果、依赖、共用文件或测试数据、计划采用的检查和完成标准。
标出哪些任务可以并行、在哪里联调、什么问题会阻塞切换。指出第一项可以开工的任务。
只交开发计划。
```

例如，双方先约定混合结果的样例数据，再分头开发界面和接口。界面开始使用真实服务返回的数据时进入联调。计划中列出的检查，执行后才会产生验证证据。

<a id="rd-implement"></a>
#### [rd-implement](../skills/rd-implement/SKILL.md) · 修复具体回归并完成自测 · [English](../../docs/user-skills-guide.md#rd-implement)

```text
$rd-implement 请在本地修复重试缺陷。AC-2 只允许重试已确认失败的记录。
A 成功、B 失败、C 结果未知，当前点击重试却发出了 B 和 C。
采用测试驱动开发（TDD）。先从正常入口写出能检出上述错误的失败测试，再做最小修复。
覆盖受影响的调用方并运行相关检查。保留无关改动，报告命令、结果和未覆盖范围。
不提交、不部署。
```

检查修复前的失败证据和修改后的通过结果。无法复现时应说明缺少什么。若做的是**保持行为不变的重构**，改为要求“先建立测试通过的基线，保持输出、错误、副作用和执行顺序不变”。

<a id="rd-code-review"></a>
#### [rd-code-review](../skills/rd-code-review/SKILL.md) · 对照需求和实际行为检查补丁 · [English](../../docs/user-skills-guide.md#rd-code-review)

```text
$rd-code-review 基于 HEAD 评审当前工作区，包含该功能的新增文件。AC-2 只允许重试已确认失败的记录。
追踪界面、直接调用 API 和旧客户端路径。检查后续是否还有保护逻辑，足以排除重复写入的推测。
每项发现给出文件与行号、触发条件、影响、严重度和回归用例。
区分既存问题和测试缺口，给出评审建议。只读。
```

界面应只提交 B 时，请求里出现 C 足以说明筛选有误。服务端仍有可能拦下请求，不能据此断定发生了重复写入。允许零发现。作者自查须标明身份，引用测试结果时注明对应版本。

<a id="rd-test"></a>
#### [rd-test](../skills/rd-test/SKILL.md) · 在指定构建上收集验收证据 · [English](../../docs/user-skills-guide.md#rd-test)

```text
$rd-test 仅在所附隔离测试版本上使用合成数据执行。AC-1 接受 1 至 5 条，其余数量在写入前拒绝。
覆盖 0、1、5、6 条。AC-2 的 T2 用例中，A 成功、B 失败、C 结果未知。
检查重试时是否只发送 B，另测键盘操作。记录可见状态、提交的 ID 和最终写入。
换一组新的隔离数据，直接向 API 提交 B、C，确认 C 未被重试。如何处理 B 等待业务规则确认。
报告目标、步骤、预期、实际、证据和状态。不改产品代码。
```

要求**设计用例**时得到的是未执行的计划，要求**编写自动化测试**时得到可运行的测试补丁，要有实际观察则明确要求**执行或复测**。模拟服务可以验证界面发出了什么，真实服务不可用时，持久化检查仍待完成。

<a id="rd-diagnose"></a>
#### [rd-diagnose](../skills/rd-diagnose/SKILL.md) · 区分二次点击、客户端重发和后台重放 · [English](../../docs/user-skills-guide.md#rd-diagnose)

```text
$rd-diagnose 调查所附故障版本在超时后疑似重复写入的问题。
对比脱敏的故障记录和正常记录，按业务标识关联用户操作、客户端发送、后台执行和最终写入。
分别检验二次点击、客户端自动重试和后台任务重放，说明什么证据能排除各项原因。
给出最小复现步骤或缺少的观察。只读，不重放请求，不修复。
```

后台执行两次，可能最终只写入一次。单凭超时无法判断原因。写入结果未知时先按业务标识对账，确认后再考虑重试。已获修复授权时，将失败用例和证据交给 [rd-implement](#rd-implement)。

<a id="handoff-example"></a>
### 测试发现问题后，怎样交给开发并复测

**跟一条记录走完评审和测试。** 假设 A 成功，B 失败，C 超时。页面应只允许重试 B。设计文档如果允许重试 C，应作为文档问题提出。补丁如果确实会把 B、C 一起发送，应给出对应的代码路径。测试时还要捕获实际重试请求并检查最终状态。仅看按钮变灰，无法判断 API 是否也遵守 AC-2。

以下是 **demo-17 测试报告的示例摘录**。这里的组件测试可以独立运行，键盘用例需要浏览器。

| 用例 | 预期 | 实际观察 | 状态 |
|---|---|---|---|
| AC-1 · T1 · 6 条记录 | 写入前拒绝 | 请求被拒绝，未记录到写入 | 通过 |
| AC-2 · T2 · 混合结果，界面组件 | 只发送 B | 捕获的请求包含 B、C，持久化结果未验证 | 失败 |
| AC-2 · T3 · 键盘操作 | 焦点能移至重试按钮并触发重试 | 缺少必要的浏览器环境 | 受阻 |
| AC-1 · T4 · 空列表 | 写入前拒绝 | 仅完成用例设计 | 未运行 |

需要修复并复测时，保留首次失败证据，标出修复版本，另记复测结果。复测通过的结论只适用于复测对应的版本。详见[贯穿示例与命名取舍](rd-engineering.md)。

**修复后的续接提示词**（替换两个示例版本号，并附上原测试报告）

```text
$rd-test 在相同的隔离环境里，用 demo-18 复测 demo-17 的 T2。
A 成功、B 失败、C 超时。原版本重试时发出了 B 和 C，预期只发送 B。
保留 demo-17 的失败记录，单独记录 demo-18 提交的 ID 和最终状态。
如果服务离线，说明界面检查证实了什么，并把持久化检查标为受阻。
```

### 说明结论，或组织跨阶段交付

<a id="rd-writing"></a>
#### [rd-writing](../skills/rd-writing/SKILL.md) · 帮助运维负责人决定下一步 · [English](../../docs/user-skills-guide.md#rd-writing)

```text
$rd-writing 依据所附已核验的测试报告，为运维负责人写一页决策简报。
说明现有证据能否支持小范围试点。每项结果引用对应的构建和用例。
写清支持继续试点的最强理由、尚未完成的键盘检查，以及仍需负责人作出的决定。
不宣布上线。在对话里返回草稿。
```

逐项核对数字和适用范围。简报可以解释用例失败的影响，原因尚未查清时保留不确定性。若关键事实仍有争议，可用 [rd-research](#rd-research) 补证后再定稿。

即使只纠正一句话里的事实或数字，也请提供原文和所依据的记录。[共享项目模板](../codex/project/AGENTS.md.template)将这类修订交给 `rd-writing`。如果只安装了 Skill，需要它处理这类修订时，可以在 Codex 中点名 `$rd-writing`。

编写[研发文档](../skills/rd-writing/references/engineering-documentation.md)时，提供既有行为或决策的依据。例如，请它在 README 中说明请求超时后如何查询状态、何时停止。团队还需要制定重试契约时，使用 [rd-design](#rd-design)。另装了中文技术写作工具时，[按交付物和动作选择入口](#chinese-editing)。

<a id="rd-delivery"></a>
#### [rd-delivery](../skills/rd-delivery/SKILL.md) · 协调多个阶段，明确进入下一阶段的条件 · [English](../../docs/user-skills-guide.md#rd-delivery)

```text
$rd-delivery 请跨会话编排 PRD、SDD、实现和验收。只维护 docs/batch-delivery.md 这一份交付索引。
链接各项权威材料，标出负责人、依赖、决策和阶段退出检查。
从 AC-2 追踪到接口版本、代码版本、T2 和观察结果。列出当前可开始的工作，
以及 AC-2 变化后需要重新核验的结论。本次只授权更新索引，不写代码、不代为批准、不部署。
```

只有明确要求编排、阶段门禁或持久的跨会话交接时才用这个工作流。索引应分开记录自动检查结果与负责人在特定日期作出的决定。单纯要两份文档可以分别交给对应工作流。只需一段会话续接说明时用 [codex-handoff](#codex-handoff)。

<a id="visual"></a>
## 4. 给文档配图、试做原型、润色中文文章

<a id="archify"></a>
### archify · 在文档中表达设计 · [English](../../docs/user-skills-guide.md#archify)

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
分别报告版本通道、validate、deliver、严格检查、browser-check 和人工读图结果。
```

先看 `skill-release.json` 确认安装通道。离线生成时，可为当前进程设置 `ARCHIFY_UPDATE_CHECK_DISABLED=1` 关闭更新检查，避开需要下载依赖的适配器。以上原生图的 `finalize` 需要 Chrome 或 Chromium 才能完成 `browser-check`，导出 SVG 也需要浏览器。即使已有 HTML，这两步仍可能失败。再按文档实际显示宽度检查 SVG，沿箭头逐条比对状态表和标注。浏览器检查和人工读图分别记录，未做的明确标出。

<a id="prototype"></a>
### prototype · 验证一个尚未决定的交互问题 · [English](../../docs/user-skills-guide.md#prototype)

```text
$prototype 请比较按状态分组、行内标签、独立问题面板三种布局。
每种布局使用相同的合成数据，A 成功、B 失败、C 结果未知。操作员不看颜色能否区分失败和未知？
提供方案切换，只写到 .tmp/local/prototypes/batch/，标记 PROTOTYPE。
只用现有工具，数据放在内存中。给出一条启动命令、对比任务和实际观察。
```

如果要验证逻辑，可以指定生成一份独立 HTML，让每次正常、非法、临界操作后都显示当前状态。优先在内存中保存数据，保持生产模块不变。把试出来的行为交给 `rd-ui-ux` 或 `rd-design` 记录。[原型](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)能演示一种做法，进入生产实现仍需相应授权和测试。

<a id="humanizer-zh"></a>
<a id="chinese-editing"></a>
### 选择写作入口与润色已核验的中文文章 · [English](../../docs/user-skills-guide.md#chinese-editing)

本仓库的 [rd-writing](#rd-writing) 可以独立编写技术文章。另行维护的 [techwrite-zh](https://github.com/alieismy/techwrite-zh) 也可以独立编写中文项目文档。两者同时安装时，建议在职责重叠处显式指定入口。下表提供一种可选分工，同时安装本身不决定优先级。

| 交付物和动作 | 两者均可用时的建议入口 |
|---|---|
| 起草或实质修订 README、API 指南、操作手册、版本说明、复盘或已决架构说明 | `$rd-writing`，公开发布的手册仍按手册处理 |
| 写研究综述、证据报告、决策简报或英文技术文章 | `$rd-writing` |
| 编写或改编中文技术文章、教程、评测或技术白皮书 | `$techwrite-zh`，包括面向知乎、微信公众号或 X 的 AI 与软件开发稿件 |
| 审校现有中文技术文档的技术含义或受控润色指定文字 | `$techwrite-zh`。只要求审校时不改稿。需要独立评审结论时用 [rd-doc-review](#rd-doc-review) |
| 起草或实质修订政策、时政等非技术专业文章 | `$rd-writing`。仅改措辞或润色中文终稿时直接提出要求 |

**先核对已安装的版本。** 套件需 `v5.2.0` 或更高版本，TechWrite ZH 需 `v0.2.0` 或更高版本。套件 `v5.1.0` 没有研发文档模式，TechWrite ZH `v0.1.0` 没有平台改编、终稿润色和中文排版指南。不清楚装的是哪个版本时，检查 `rd-writing` 下是否有 `references/engineering-documentation.md`，`techwrite-zh` 下是否有 `references/typography.md`。版本较旧时，说明限制，在可用范围内直接提出要求。

**同一版稿件只做一次终稿润色。** 混合稿按读者的主要问题选择。例如，分析 AI 监管政策影响属于政策稿，教开发者实现同一项要求属于技术稿。核验事实、引用、论证和结论后，技术稿用 `$techwrite-zh`，政策稿直接提出编辑要求。已润色的同版稿件只复核等义性。换平台本身不触发第二遍润色。

原选集收录了 [humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md)。本仓库不依赖这两个外部 Skill。下面的请求可直接提出，也可交给选定的编辑工具。

```text
只润色所附已核验的中文文章，面向指定读者。删掉重复表达和空泛宣传，保留作者语气。
锁定数字、日期、版本、引用链接、动作主体、否定词、限定条件、因果强度和结论。
不确定能否保持原意的句子保留原文，另作说明。返回完整中文正文，不写回文件。
```

对照原文逐句复核。例如，把“试点中观察到”写成“生产环境已证明”，就改变了证据强度，必须恢复原有限定。英文文章、需求、可研、方案、设计、标准、合同、验收指标、评审发现、命令、代码、配置和日志均排除在这个流程之外。

<a id="engineering"></a>
## 5. 专项工程工具何时值得用

<a id="performance-optimization"></a>
### performance-optimization · 测量慢查询的优化收益和代价 · [English](../../docs/user-skills-guide.md#performance-optimization)

```text
$performance-optimization 所附查询计划显示耗时集中在状态查询。仅在可丢弃的本地基准测试数据库中，
对比现有方案和新增一个候选索引的效果。固定数据集、并发量、预热方式和缓存条件，重复测量。
核对两组查询结果完全相同，报告 p95 延迟、波动、写入代价和是否保留索引的建议。
不改应用源码和共享数据库。
```

第 95 百分位延迟（p95）反映样本中较慢的一端。若两组差异没有超出多次运行的正常波动，收益仍不确定。保留输入、命令和原始测量结果。只有变慢现象、尚未定位时，先用 [rd-diagnose](#rd-diagnose)。

<a id="security-and-hardening"></a>
### security-and-hardening · 检查导出功能的权限边界 · [English](../../docs/user-skills-guide.md#security-and-hardening)

```text
$security-and-hardening 只读检查所附导出设计、本地补丁及相关测试。列出受保护的数据、各个标识符的提供方，
指出服务端在哪里检查访问权限。依据所附角色权限表，使用合成数据设计一个允许用例和一个拒绝用例。
说明现有控制、有证据支持的缺口、最小整改措施和剩余风险。
不访问在线系统，不修改代码。
```

评审人应能定位授权判断，知道每个用例该观察什么。例如，有权用户拿到预期记录，无权用户拿不到记录。拟议用例与实测结果分开陈述。

<a id="typesafe-ai"></a>
### typesafe-ai · 用 Jev 设计工单分流 · [English](../../docs/user-skills-guide.md#typesafe-ai)

```text
$typesafe-ai 为客服工单设计 Jev 分流方案，候选去向为账务和技术支持。
阅读当前 TypeSafe 官方文档。只用合成样例，包含“修改地址”和一条同时提出两种请求的工单。
给出最少输入字段、返回类型明确的问题、无匹配或超时的处理方式、人工复核规则及带标签的评估样本。
在对话里返回方案，不调用真实推理接口，不更新工单，不写文件。
```

在 [TypeSafe 的问题类型](https://docs.typesafe.ai/primitives)中，`Choice` 选类别，`Noul` 估计答案为“是”的概率，`Score` 评估有顺序的等级。如果可能没有匹配项，可以另设一道“是否存在合适类别”的判断题。[概率分布](https://docs.typesafe.ai/confidence)很集中时也可能判断错误，参见[本仓库的 Jev 试验](jev-pilot.md)。权限检查和实际操作由应用代码控制。合成示例用于说明分流设计，准确率要用有代表性的标注数据另行评估。

<a id="wizard"></a>
### wizard · 引导操作者完成必须由人执行的配置 · [English](../../docs/user-skills-guide.md#wizard)

```text
$wizard 按 .env.example 和所附入门材料规划 Bash 配置向导。先列人工步骤和已核实的菜单路径，
写清每个值的来源、去向及是否保密。我确认各阶段后，再起草 tools/setup.sh，
给出 Git Bash 启动方式。检查语法，用假值在隔离目录验证文件读写，覆盖跳过步骤和失败恢复。
不要代替操作者执行完整交互流程，不读取真实秘密值，不写入外部账户。
```

使用[人工配置向导](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)时，让操作者直接录入秘密值。先用 `bash -n tools/setup.sh` 检查草稿语法，再用真实配置读取器和假值验证空格、引号、`#` 等能否正确读回。写入失败后先核对目标和备份，再决定是否重试。验证结果时避免显示秘密值。分别测试首次输入和按回车保留原值。若缺少实际读取器，应标明脚本为尚未验证的草稿。

<a id="web"></a>
## 6. 六个 Tavily Skill 怎么选

需要把外部证据和本地行为放在一起作工程判断时，选 `rd-research`。已经明确需要从网上拿到哪类信息时，按下表选用 [Tavily 工作流](https://github.com/tavily-ai/skills#workflow)。先确认当前入口实际能调用的工具、认证和额度。对外查询只使用公开或脱敏材料，排除私有文件、凭据和内部网址。

[Codex 配置示例](../codex/examples/config.example.toml)默认关闭 Tavily 服务，允许列表中只有 `tavily_search` 和 `tavily_extract`。需要 Map 或 Crawl 时，先查看当前客户端实际提供的工具。下文的公开检索示例假定已有获准使用的连接。缺少依赖时说明缺口，不自动安装、初始化或变更账户。

<a id="tavily-search"></a>
### tavily-search · 回到原始出处查一个事实 · [English](../../docs/user-skills-guide.md#tavily-search)

```text
$tavily-search 查找公开 Python 包 httpx 的官方安装页。针对最新稳定版，
用已发布的软件包元数据核对最低 Python 版本要求。
返回发行版本、版本约束、原文链接和核对日期。指出文档与该版本之间的差异。不安装软件。
```

找来源用 Search，已知网址读正文用 Extract。条件允许时，用 Map 在站点内找页面，用限定范围的 Crawl 阅读一组页面。检查提取失败的条目。搜索摘要可能对应另一个版本。

<a id="tavily-research"></a>
### tavily-research · 按多个维度综合公开证据 · [English](../../docs/user-skills-guide.md#tavily-research)

```text
$tavily-research 为 Python 服务比较 HTTPX、Requests 和 aiohttp。核对支持的 Python 版本、
超时行为、异步用法和维护情况。查阅官方文档和发布记录。
请在表格中逐项标注来源和核对日期，指出资料之间的冲突。用短报告总结迁移成本，标明哪些是估算。
只用公开信息，在对话中回答，不写文件。
```

检查所选版本是否可比、重要结论能否追到出处、未知项是否清楚。此处由助手综合公开材料。如果决策还取决于本地部署，把环境约束和依赖锁文件交给 [rd-research](#rd-research)。

<a id="tavily-entity"></a>
### tavily-entity · 为已有名单逐行补充信息 · [English](../../docs/user-skills-guide.md#tavily-entity)

```text
$tavily-entity 请处理 vendors.csv 中的三家公开机构。保留原始列、行号和顺序。
补充官网域名和总部所在地，每个新增字段都要有出处，并给出行状态。
用两个标识确认身份，无法消歧的字段留空并说明同名冲突。
在原文件旁另存带日期的 CSV，报告行数统计和路径，不更新客户关系管理系统。
```

检查行数是否不变、未能确认的记录是否仍在。机构名与其自有域名相符可以帮助确认身份。行状态应为 `filled` 或 `unresolved`。这套配置中，批次超过 25 行要先确认。

<a id="tavily-list"></a>
### tavily-list · 在给定范围内发现新候选 · [English](../../docs/user-skills-guide.md#tavily-list)

```text
$tavily-list 查找最多十个支持离线导出 SVG 的开源画图工具。
列出项目名、主仓库、许可和支持离线导出的证据链接，排除只能在线使用的工具。
按仓库合并别名。在对话中返回表格，并在 lists/ 下另存一份新文件。
说明覆盖了哪些来源、合并了哪些条目、为何停止检索。不安装软件。
```

在线演示里有导出按钮，仍不足以确认能离线使用。核对每项入选证据，表格只代表本轮检索范围。第二轮可附上原表，要求仅追加去重后的新条目。

<a id="tavily-monitor"></a>
### tavily-monitor · 为后续比较保存基线 · [English](../../docs/user-skills-guide.md#tavily-monitor)

```text
$tavily-monitor 使用所附两个公开更新日志网址，准备每周检查已发布版本号的变化。
现在只提取一次正文，在新目录 monitors/SDK version changes/ 中保存监控定义和基线。
给出当前版本号和提醒规则。抓取失败时保留上一次有效快照。
不创建定时任务，不发送提醒。
```

检查是否有 `monitor.md` 和 `snapshot.json`。固定页面先比较正文哈希值，再核对变化片段。主题监控比较新增网址。[Search API](https://docs.tavily.com/documentation/api-reference/endpoint/search#body-max-age-hours) 的 `max_age_hours` 限制缓存年龄，使用前确认入口是否支持该参数。文章发布日期需要另查。修改网址或查询条件后要另建基线。自动运行还需要调度器和任务已注册的证据。

<a id="tavily-sdk"></a>
### tavily-sdk · 给应用接入检索功能 · [English](../../docs/user-skills-guide.md#tavily-sdk)

```text
$tavily-sdk 根据所附锁文件中的 Python SDK 版本，在对话中起草搜索和正文提取函数。
给每段正文保留来源网址，单列提取失败的网址。
用样例响应展示空结果、部分提取失败和超时的测试。按锁定版本核对方法名。
不安装依赖，不使用凭据，不发起真实请求。
```

示例代码应区分没有命中和调用失败。部分失败后仍应能追踪每段正文的来源。使用托管的 [Research API](https://docs.tavily.com/documentation/api-reference/endpoint/research) 时，保留 `request_id`，确认任务完成后再报告结果。由当前助手综合资料写报告的场景见 [tavily-research](#tavily-research)。

<a id="manage"></a>
## 7. 管理工作环境，交接下一次会话

<a id="codex-context-audit"></a>
### codex-context-audit · 查找重复入口或意外指令的来源 · [English](../../docs/user-skills-guide.md#codex-context-audit)

```text
$codex-context-audit 从当前项目目录排查为什么能看到两个 rd-test 入口。
只读检查相关指令文件、配置来源和 Skill 元数据。按作用域标明每个入口的来源。
把已证实的重名和推测的能力重叠分开。隐去个人路径。
不读会话正文，不改配置，不删除任何内容。
```

核对证据是否来自当前工作目录和客户端，未知部分是否列出。仅凭两个目录无法判断实际调用了哪一个。需要按授权调整可见性时，用 [codex-skill-governance](#codex-skill-governance)。

<a id="codex-skill-governance"></a>
### codex-skill-governance · 预演调整 Skill 可见性的影响 · [English](../../docs/user-skills-guide.md#codex-skill-governance)

```text
$codex-skill-governance 只读清点用户级 Skill，分开列出文件存在、配置启用和本次会话可见三种状态。
根据可用元数据估算最近 30 天的使用情况，列出证据缺口。
给出建议调整的条目、备份与恢复步骤，以及变更后的核验方法。
不读聊天正文，不改配置，不禁用、不卸载。
```

没有使用记录，也可能是统计不完整。调整配置前明确获准变更的目标并保留备份。调整后分别核对保存的设置和新会话中的可见性。此次范围不含项目级和系统级入口。

<a id="find-skills"></a>
### find-skills · 安装前比较第三方候选 · [English](../../docs/user-skills-guide.md#find-skills)

```text
$find-skills 已有 rd-test 和 rd-diagnose。先检查它们能否满足排查界面测试偶发失败的需要。
若有具体缺口，查公开目录，最多找三个候选。
对比源码版本、增量能力、许可、脚本、依赖及权限。给出候选清单，或建议沿用现有工具。
不执行软件包，不安装。
```

若客户端能看到该入口，显式点名调用。[目录条目](https://github.com/vercel-labs/skills)只提供线索，采用前要检查实际分发内容。后续安装须明确来源、目标目录、覆盖范围与恢复办法。

<a id="writing-for-agents"></a>
### writing-for-agents · 写出代理可以遵循的指令 · [English](../../docs/user-skills-guide.md#writing-for-agents)

```text
$writing-for-agents 为批量审核测试失败的处理流程，起草一段更简短的 AGENTS.md 指令。
保留触发条件、必需证据、停止条件和指向既有操作手册的链接。
给出一个应触发和一个不应触发的请求，标出无法解析的引用。
在对话里返回建议稿和理由，所有文件保持不变。
```

看代理能否在打开操作手册前就判断是否应当执行这条指令。细节只在一个可访问的位置维护。评审人还应能判断何时算完成。

<a id="skill-maintenance-review"></a>
### skill-maintenance-review · 分享前检查 Skill 分发包 · [English](../../docs/user-skills-guide.md#skill-maintenance-review)

```text
$skill-maintenance-review 只读审查所附 Skill 目录及其译本。检查名称、触发条件、引用、脚本、资源、
运行依赖、权限与许可。检查相对引用是否落在包内。用一个应触发的请求和一个相近但不应触发的请求检验边界。
不执行不受信任的脚本。按位置、证据、影响、严重度和整改建议报告问题。不发布、不提交。
```

核对接收者能否拿到必需文件，以及两种语言的指令是否等效。静态检查、实际调用、发布状态分别记录。即使已成功导入，运行行为仍需验证。

<a id="codex-handoff"></a>
### codex-handoff · 让下一次会话接上同一项工作 · [English](../../docs/user-skills-guide.md#codex-handoff)

```text
$codex-handoff 请在对话中为尚未完成的 T2 复测写一份精简交接说明。保留范围、已获授权的动作、决策、
权威路径、当前版本、未提交改动、已观察到的失败、受阻检查和恢复所需的信息。
省略聊天记录、秘密值和原始日志。结尾写出第一项可以安全执行的操作及其完成标准。
不创建、不迁移任务。
```

把交接说明粘贴到新会话，重新打开所指文件并核对工作区。例如，第一步可以是确认测试服务器实际运行的构建。若已明确要求跨阶段编排，直接指向 [rd-delivery](#rd-delivery) 索引。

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
