# 从产品需求到可用软件

2026-12-12 工程能力取舍与本地验证。全套能力见[职责地图](rd-skills-assessment.md)，旧版本升级见[迁移步骤](installation.md#migrate-from-rd-review)。

## 从哪个入口开始

按用户要拿到的结果选范围最窄的工作流。产品需求文档（PRD）既可以单独交付，也可以作为设计、实现、测试或评审的依据。明确的验收示例已经足够时，可以直接实现并自测。需要多份产出时，只有用户明确要求协调阶段、管理门禁或持久化交接，才启用编排。

## 为什么保留 16 个入口

九项发布版覆盖文档、设计与编排。十三项预览版区分了文档和代码评审，并补上交互设计、代码实现和功能测试。即使没有授权修改软件，以下三类任务也可以独立交付。

| 请求 | 责任入口与完成条件 | 相邻工作 |
|---|---|---|
| 改一个数据字段会影响哪些消费者？ | `rd-codebase` 给出现状路径和未确认项。 | `rd-design` 负责目标契约。 |
| 两个功能能否并行开发？ | `rd-dev-plan` 交付任务顺序、并行条件和验证点。 | `rd-delivery` 负责明确要求的阶段协调、门禁或持久化交接。 |
| 写入超时是否导致重复记录？ | `rd-diagnose` 区分原因，或指出还缺哪项观察。 | `rd-implement` 负责获准的修复。 |

### 为什么选 rd-test

功能验收仍是常用场景。同一流程还负责单元、契约、集成、探索性测试、界面核验和回归。名称 `rd-code-test` 容易让人误以为需要源码，弱化对运行中产品的黑盒测试。`rd-test` 可以独立交付测试方案、测试代码、执行或复验报告，每种交付物需要的证据不同。例如，用例可以规定提交失败后键盘焦点回到错误字段，确认该行为则需要在目标界面上实际观察。只设计时标为**未运行**。已要求执行且环境明确不可用时，相关核验标为**受阻**。

功能实现自带的开发自测归 `rd-implement`。独立判断实现及测试代码质量归 `rd-code-review`，文档和开发计划评审归 `rd-doc-review`。PRD 归 `rd-requirement`，架构选择归 `rd-solution`，软件详细设计归 `rd-design`。每类工作只分发一个现行责任入口。

综合工程 Skill 可以减少候选数量，代价是同一段描述要同时处理只读、规划、改码和验证权限。这里按可独立交付的结果拆分。对角色适配的判断为高置信度，对跨项目稳定选中的判断为中等置信度。更多描述和双语维护会增加成本。反复出现选择歧义时，应先用相同请求对照旧路由。

## 贯穿示例

以下是合成设计案例。运营员每次最多复核五条记录，旧方案曾考虑超时后整批重发。通过一条验收决策，可以看出不同角色分别需要处理什么。实际任务只选用需要的行。

| 责任入口 | 下游需要的依据或决策 |
|---|---|
| `rd-codebase` | 沿现有按钮、重试处理、后台任务追到写入点，查找旧状态字段的消费者，区分已启用路径和仅在源码中存在的可能路径。 |
| `rd-requirement` | R1 允许每批一至五条。AC-1 要求六条时拒绝且不改变状态。AC-2 只允许重试明确失败项。缩短处理时间是待验证假设，先采集现有单条用时再定目标。 |
| `rd-ui-ux` | 结果区区分成功、明确失败和结果未知。保留失败项输入，焦点移至结果摘要，仅明确失败行可重试。窄屏采用便于阅读的卡片布局。 |
| `rd-solution` / `rd-design` | 架构未定时，在同样的延迟和恢复要求下比较同步完成与状态查询。确定查询方案后，规定逐条状态归属、结果关联、查询返回及旧调用方影响。 |
| `rd-doc-review` | 交互规格对未知结果提供“全部重试”，与 AC-2 冲突。定位控件并要求修订，结论限定于文档。 |
| `rd-dev-plan` | 先约定逐项状态，再使用隔离样例分别开发界面和服务，最后用同一批混合结果进行集成验证。切换期间保留旧读取方兼容性。 |
| `rd-implement` | 通过现有入口打通一条可用路径，检查五条与六条的边界，再处理混合结果。同步调用方和必要的测试数据，记录变更版本和自测。 |
| `rd-code-review` | 沿事件处理和服务端追踪重试集合。如果筛选条件是“所有未成功项”，会选入未知项。先查下游是否有保护，再判断会不会造成重复操作。 |
| `rd-test` | T2 准备三条测试记录，分别返回成功、失败和未知。重试一次，观察界面状态与实际提交的记录编号，预期只有失败项。模拟可检查界面选择逻辑。若要求真实持久化而服务离线，该项标为受阻。 |
| `rd-diagnose` | 若出现重复记录，按条目键核对请求、后台执行和实际提交。仅凭超时无法定位重复发生在哪一层。结果未知时避免盲目重放。 |
| `rd-delivery` | 明确要求编排时，从 AC-2 链接到已批准状态、接口版本、补丁、指定构建上的 T2 与待决事项。AC-2 变化时重新核验受影响结果。 |

没有既有编号时，稳定的章节或示例定位就够用，无须另建需求台账。评审可以没有问题。开发自测能证明同一构建和环境下的相同结果时，可复用该证据。

## 来源、取舍与限制

本次评估关注能否独立交付、能否补齐已确认的交接缺口，以及两个客户端是否都能使用。2026-12-12 通过 GitHub 读取指定仓库默认分支固定提交的代表性正文。检索词包括 `engineering skills code-review qa-only incremental implementation TDD` 和 `PRD UI UX Pro Max prd manager`。复核时打开表中固定版本，检查工作流、产出、前提和副作用。每个来源都有代表性机制足以判断取舍后停止扩展。表中区分源码指令和本仓库判断，未运行上游项目，也没有测量相对效能。多库采用同一模式不能独立证明其性能收益。

| 固定版本与原文 | 核实的机制 | 本项目取舍 |
|---|---|---|
| [affaan-m/ECC · `4adeee6`](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/tdd-workflow/SKILL.md) | 把计划里的行为改写为可测承诺，关联失败证据与修复。 | `rd-implement` 在有检出价值时采用。覆盖率和 Git 规则沿用项目约定，统一 80% 容易让行数掩盖行为缺口。 |
| [mattpocock/skills · `26fa27a`](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/code-review/SKILL.md) | 固定差异范围，分别检查需求符合性与工程质量。 | `rd-code-review` 加入反证和基线归因。缺规格时限定相应维度，不强制工单系统和双代理。 |
| [DietrichGebert/ponytail · `ebd1742`](https://github.com/DietrichGebert/ponytail/blob/ebd1742556064e4e87d94a8060ab19626d48bef8/skills/ponytail/SKILL.md) | 小改动仍可能需要同步调用方、测试数据和导出。 | 检查完整影响路径。短 diff 也可能漏掉调用方或恢复场景，不引入人格模式和规模指标。 |
| [garrytan/gstack · `2a66113`](https://github.com/garrytan/gstack/blob/2a6611374cca8e2173ea3360d0fbd62e111e54d2/qa-only/sections/exploratory.md) | 把探索取证和修复分开，先明确目标、风险、隔离方式和预期观察。 | `rd-test` 可只测试。无需绑定浏览器、自动修复、打分或发布 PR。 |
| [addyosmani/agent-skills · `57d90c8`](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md) | 跨层完成一段可用行为，验证后再扩大。 | 共享接口可契约先行，关键未知项可先验证。不要求每段自动提交。 |
| [open-gsd/gsd-core · `3f3ee1b`](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-verifier.md) | 从承诺的结果反推验证路径，文件存在或调用连通仍可能只到占位实现。 | 区分实现、接通与实际观察。仅参考 `next` 快照的取证思路，不绑定规划目录和 CLI。 |
| [wshobson/agents · `5f9deaa`](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/developer-essentials/skills/e2e-testing-patterns/SKILL.md) | 端到端测试聚焦重要用户路径，使用隔离数据和稳定的观察点。 | 选择真正能观察验收条件的测试层，不绑定浏览器技术栈或强制页面对象抽象。 |
| [zjp1997720/zhijian-skills · `2ce9185`](https://github.com/zjp1997720/zhijian-skills/blob/2ce91858fc19ab4a96cfda7e21222fcc1ba2dd25/skills/light-plan-and-work/SKILL.md) | 自行处理可逆选择，把验证证据与有边界的任务关联。 | 先运行最能揭示问题的小范围检查，再完成适用门禁。不固定步骤数或宿主专用任务清单。 |
| [multica-ai/andrej-karpathy-skills · `2c60614`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md) | 披露关键假设，让每处改动能追溯到请求。 | 用于实现和评审。新增常驻通用行为 Skill 会重复全局规则。 |
| [nextlevelbuilder/ui-ux-pro-max-skill · `95b29e8`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/95b29e8302d486bb41278b3e0d3602637d7e059a/.claude/skills/ui-ux-pro-max/SKILL.md) | 沿用共享视觉基线，解释单页例外，尽早设计无障碍行为。 | `rd-ui-ux` 明确状态、焦点、响应式层级和恢复。沿用项目设计变量和目标标准，不引入目录数据、检索脚本或通用尺寸。 |
| [alirezarezvani/claude-skills · `40b19f3`](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/code-to-prd/skills/code-to-prd/SKILL.md) | 从入口、数据、权限和可见行为还原存量产品。 | 用于存量产品 PRD，标明推测意图和拟变更。当前实现不能单独决定目标业务规则。 |
| [deanpeters/Product-Manager-Skills · `222e27f`](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/prd-development/SKILL.md) | 将用户痛点与证据、验收和需要保持稳定的指标关联。 | 区分交付验收与上线后效果，未知基线留空并给出采集方式。不移植工作坊顺序或模板。 |
| [wlzh/prd-manager · `9778ed3`](https://github.com/wlzh/prd-manager/blob/9778ed300a51dfd6d67422f11437d3a40b4fc63d/SKILL.md) | 分开产品意图、界面设计、技术契约与计划。 | 跨职责复用已有编号，尊重项目约定，不强制文档套数、版本目录或重复确认。 |

本次新增内容独立编写，使用合成案例。[Product Manager Skills 许可正文](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/LICENSE) 标明 CC BY-NC-SA 4.0。Multica 所查文件元数据声明 MIT，本次未核到对应的仓库许可文件。两者的模板、案例和可执行资产均未随本套件分发。

## 工程工作流的补充依据

复查时按链接中的修订核对以下文件。gstack 和 UI UX Pro Max 的补查修订晚于上表。套件吸收其中的方法，外部工具保持可选。

| 来源 | 本仓库的取舍 |
|---|---|
| [ECC](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/change-impact/SKILL.md) · [GSD](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-codebase-mapper.md) | `rd-codebase` 双向追踪调用方、状态与下游读取者。路径可达性无法确认时，标出缺口和验证办法。 |
| [to-tickets](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/to-tickets/SKILL.md) · [contract-first](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/contract-first/SKILL.md) · [GSD](https://github.com/open-gsd/gsd-core/blob/3f3ee1b975b0b93de90370edf59e268539a772e1/agents/gsd-plan-checker.md) | `rd-dev-plan` 按用户结果拆分任务，安排共享契约与集成检查。`rd-doc-review` 可独立质疑计划，无须建工单。 |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/diagnosing-bugs/SKILL.md) · [test-audit](https://github.com/garrytan/gstack/blob/e0a65c4fbc806f1d6a4b44790c52ca7b8d7b6dac/test-audit/SKILL.md) | `rd-diagnose` 区分准备失败和目标症状。`rd-test` 核对断言是否实际执行、是否能检出回归。 |
| [ADR](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/documentation-generation/skills/architecture-decision-records/SKILL.md) · [Migration](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/deprecation-and-migration/SKILL.md) | `rd-solution` 记录架构决策与重新评估条件。`rd-design` 和 `rd-dev-plan` 把旧客户端兼容要求落实到切换与恢复。 |
| [Design system](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/24355cfcc5296872bd9ebda9fe523f8b92230075/src/ui-ux-pro-max/scripts/design_system.py) · [Design QA](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/design-qa/SKILL.md) | `rd-ui-ux` 继承设计系统并说明页面例外。`rd-test` 在指定构建和视口验证实际效果。 |
| [Assumption mapping](https://github.com/deanpeters/Product-Manager-Skills/blob/222e27f4101d38146583874a92720593679dd809/skills/assumption-mapping/SKILL.md) · [PRD v2](https://github.com/wlzh/prd-manager/blob/9778ed300a51dfd6d67422f11437d3a40b4fc63d/SKILL_v2.md) | `rd-requirement` 区分待证假设与验收决定。`rd-feasibility` 可提出范围明确的试验。需求发生变更时，仅重查受影响的下游证据。 |

## 用户级方法评估

以下名称用于定位可比较的本地工作流。使用本套件无须预先安装个人 Skills。已有专业工具可以保留，每次交付选择一个主要责任入口即可。

| 候选 | 吸收内容 | 保持可选 |
|---|---|---|
| `grilling`、`domain-modeling`、`codebase-design` | 先查事实，再问决策。沿用项目术语，说明调用方必须知道的约束。 | 专门访谈、词汇表变更、架构决策记录和模块原型对比。 |
| `prototype` | 按需隔离设计实验，说明能证明的范围。 | 正式界面代码、真实用户研究和设计签字分别取证。 |
| `implement`、`tdd`、`diagnosing-bugs` | 沿用既有任务拆分，尽量先捕捉相关失败，再实现有限变更，通过正常入口复验。 | 每次改动自动开展诊断、强制先测后写或每个测试边界单独确认。 |
| `code-review`、`code-simplification` | 固定暂存区、工作区或提交范围，分别检查需求意图、错误行为和可观察等价性。 | 强制并行评审、通用风格问题和未请求的整理。 |
| `performance-optimization`、`security-and-hardening` | 证据匹配主张，变更涉及资源约束或信任边界时针对性检查。 | 性能剖析和专项加固各有独立方法与范围。 |

[测试先行与简化指南](../skills/rd-implement/references/tdd-and-refactoring.md)区分两类起点。要求测试驱动开发的新功能先用一个失败示例证明行为缺失，重构先用能通过的示例固定要保留的行为。[故障诊断](../skills/rd-diagnose/SKILL.md)同时保留原始症状与缩减案例，获准修复后分别复验。[软件测试](../skills/rd-test/SKILL.md)区分对可观察契约和内部实现细节的断言。

测试框架或环境维护成为独立产品时，再评估专门的测试自动化 Skill。部署和发布执行继续由对应工作流处理。

## 如何判断是否值得沿用

[Codex 官方说明](https://learn.chatgpt.com/docs/build-skills)和 [Claude Code 官方说明](https://code.claude.com/docs/en/skills)均支持描述匹配和显式调用。客户端能列出 Skill 和实际使用正文需要分开验证。[本机行为记录](compatibility.md#rd-engineering-smoke)列出观察边界，后续对照可参考 [Agent Skills 评估指南](https://agentskills.io/skill-creation/evaluating-skills)。

在具体项目中选一个代表功能和一个相邻但不应触发的请求。检查交付物能否选中预期入口、每条重要验收条件是否有证据或明确缺口、只读评审是否保持只读。记录工具能力、版本、环境和待决事项。若意图被静默改变、模拟结果被当作真实验收或触发未请求操作，应停止扩大采用并依据迁移说明恢复旧套件。要判断质量净收益，应对同一任务的输出与成本做配对比较。
