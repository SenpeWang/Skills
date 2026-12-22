# pstack 中文阅读译本

本目录仅用于个人阅读理解，与 [`../../skills/`](../../skills/) 完全隔离。安装或复制 `pstack/skills/<name>/` 时，不会把本目录下的中文文件一起下载或加载进 Agent 上下文。

- **来源**：[`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack)（MIT License，见 [`../../LICENSE`](../../LICENSE)）
- **保留数量**：50 个通用去平台化 skill（26 个工作流/工具类 + 24 个 `principle-*` 原则类）；`tdd` 已与原有通用 TDD 合并至仓库顶层 [`../../../tdd/`](../../../tdd/)
- **译本文件**：
  - [工作流与工具类译本（A–M，15 个）](./workflows-a-m.md)
  - [工作流与工具类译本（N–Z，11 个，另含已合并 `tdd` 的指针）](./workflows-n-z.md)
  - [工程原则类译本（24 个）](./principles.md)

## 收录清单与去平台化说明

### 已剔除的 9 个 skill

| 名称 | 剔除原因 |
| --- | --- |
| `poteto-mode` | 深度绑定 Cursor 的 playbook、`bugbot`、`/loop`、`poteto-agent` 和 `cursor-team-kit` |
| `poteto-help` | Cursor 插件 `pstack` 的专属帮助向导 |
| `setup-pstack` | 写入 `~/.cursor/rules/pstack-models.mdc` 并硬编码模型 slug |
| `automate-me` | 依赖 Cursor 内置 `create-skill` 与会话目录结构 |
| `make-bot-ui` | 面向 Grok Bot webhook UI + Tailscale |
| `recall` | 硬编码 `~/.cursor/projects/.../agent-transcripts/` 路径 |
| `no-comments` | 依赖 Cursor 专属子代理 `comment-sicko` |
| `ketchup-video` | 专用 mp4 幻灯片视频渲染流程（核心同步需求已由 `ketchup` 覆盖） |
| `statechart` | TLA+ / Lean 4 重型工具链（498 个文件、4.8 MB） |

### 已清理平台依赖的 10 个保留 skill

以下 skill 保留了英文原文，仅把 Cursor/Claude 专属路径、规则文件、模型 slug 和子代理名改为通用表述（并统一移除了 frontmatter 中的 `disable-model-invocation` 与 `paths`）：

`arena`、`create-verification-skill`、`figure-it-out`、`how`、`interrogate`、`maintain-verification-skill`、`no-prose`、`reflect`、`show-me-your-work`、`swarm`

其余 41 个 skill 正文无平台依赖，仅清理了 frontmatter 中的 `disable-model-invocation`。

## 50 个保留 skill 速查表

### 工作流与工具类（26 个，另 `tdd` 已合并至顶层）

| Skill | 中文译本 | 一句话作用 |
| --- | --- | --- |
| `architect` | [A–M](./workflows-a-m.md#architect) | 写代码前先设计两种类型/签名/模块边界方案并择优 |
| `arena` | [A–M](./workflows-a-m.md#arena) | 并行跑 N 个候选方案，交叉评审选底座并嫁接亮点 |
| `benchmark-checklist` | [A–M](./workflows-a-m.md#benchmark-checklist) | 报告性能数字前做可信度体检 |
| `blast-radius` | [A–M](./workflows-a-m.md#blast-radius) | 查 diff 之外的波及范围，并运行代码证明安全前提 |
| `bro` | [A–M](./workflows-a-m.md#bro) | 把上一条回复用不带行话的直白人话重述 |
| `correct` | [A–M](./workflows-a-m.md#correct) | 按“架构→类型→lint→测试→文档”把重复错误消灭 |
| `create-formal-verification-skill` | [A–M](./workflows-a-m.md#create-formal-verification-skill) | 为高风险逻辑生成项目级形式化验证 skill |
| `create-verification-skill` | [A–M](./workflows-a-m.md#create-verification-skill) | 为项目生成带 feature map 的实机验证 skill |
| `figure-it-out` | [A–M](./workflows-a-m.md#figure-it-out) | 无现成流程时先设计可审计的执行手册并假设循环 |
| `how` | [A–M](./workflows-a-m.md#how) | 只读探索代码库并解释子系统如何运行 |
| `in-your-own-words` | [A–M](./workflows-a-m.md#in-your-own-words) | 开工前用自己的话复述用户目标与问题 |
| `interrogate` | [A–M](./workflows-a-m.md#interrogate) | 对抗式多方审查，只保留被实际运行证明的问题 |
| `ketchup` | [A–M](./workflows-a-m.md#ketchup) | 汇总上次发言后的进展与全部待拍板事项 |
| `maintain-formal-verification-skill` | [A–M](./workflows-a-m.md#maintain-formal-verification-skill) | 代码变更后同步并重跑形式化验证，区分漂移与真 bug |
| `maintain-verification-skill` | [A–M](./workflows-a-m.md#maintain-verification-skill) | 定期审计并修正验证 skill 的 feature map |
| `no-prose` | [N–Z](./workflows-n-z.md#no-prose) | 清理冗余文档规则，转成代码/类型/lint/测试并盲测裁剪 |
| `reflect` | [N–Z](./workflows-n-z.md#reflect) | 复盘对话经验并路由为对现有 skill 的修改提案 |
| `reframe` | [N–Z](./workflows-n-z.md#reframe) | 教用户专家术语和邻域类比，重写问题描述 |
| `sharpen` | [N–Z](./workflows-n-z.md#sharpen) | 把任务改得更深而非更大，重写 prompt |
| `show-me-your-work` | [N–Z](./workflows-n-z.md#show-me-your-work) | 维护只追加的 TSV 决策日志并做审计与交叉评审 |
| `swarm` | [N–Z](./workflows-n-z.md#swarm) | 并行派发 N 个 worker（分片/竞速）并汇总报告 |
| `tdd`（已合并至顶层） | [顶层 tdd](../../../tdd/SKILL.md) | 合并通用 TDD 与修 bug 回归约束/证据汇报规则 |
| `teach` | [N–Z](./workflows-n-z.md#teach) | 结合 `how` + `why` 通俗讲透一块代码或改动 |
| `technical-writing` | [N–Z](./workflows-n-z.md#technical-writing) | 分层技术写作标准（Diátaxis + Google Style + STE + Global English） |
| `typescript-best-practices` | [N–Z](./workflows-n-z.md#typescript-best-practices) | TypeScript 最佳实践（前置应用 `type-system-discipline`） |
| `unslop` | [N–Z](./workflows-n-z.md#unslop) | 扫描并去除文本中的 AI 味/套话 |
| `why` | [N–Z](./workflows-n-z.md#why) | 从 commit/PR 等历史记录回答“为什么这么设计” |

### 工程原则类（24 个）

全部收录于 [`principles.md`](./principles.md)，按 Core（10）、Architecture（6）、Verification（5）、Delegation（2）、Meta（1）分组。
