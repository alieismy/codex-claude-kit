# 任务提示词入口

研究、设计、写作、开发和交付等任务，可直接选用[日常工作通用提示词](docs/everyday-prompts.md)，无需安装 Skill。

需要显式调用 Skill 时，按客户端选择对应的指南。

- [Codex 任务提示词](codex/examples/PROMPTS.md)，使用 `$rd-*` 调用。
- [Claude Code 任务提示词](claude/examples/PROMPTS.md)，使用本地 `/rd-*` 或账户同步 `/anthropic-skills:rd-*` 调用（账户插件为 `/rd-*:rd-*`）。
- [英文提示词入口](../PROMPTS.md)。

账户级定制见 [ChatGPT 网页版专用指令](docs/personalized-custom-instructions.md)或 [Instructions for Claude（仅英文版）](../docs/claude-personalized-instructions.md)。账户指令与本地代理任务提示词的安装位置和权限作用域分别适用。
