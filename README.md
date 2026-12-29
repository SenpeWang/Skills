# Skills

Senpe 的个人 Agent Skills 集合。每个子目录是一个独立的 skill，入口为该目录下的 `SKILL.md`（YAML frontmatter 中的 `name` / `description` 决定触发时机）。

## 目录

| Skill | 说明 |
|-------|------|
| [`code-review`](code-review/) | 只读代码审查：按编码规范与需求两条轴线审查分支、PR 或未提交改动 |
| [`commit-github`](commit-github/) | 按 Conventional Commits 与仓库规范整理提交、推送分支、发 PR 与跟进审查 |
| [`coseg`](coseg/) | 病理组织语义分割与细胞核实例分割的两阶段跨任务协同研究规范与实验工作流（Co-Seg++） |
| [`lark`](lark/) | 飞书 / Lark 全功能统一入口（基于 `lark-cli`），含 24 个官方子模块（文档、知识库、表格、多维表格、IM、日历、任务等） |
| [`pstack`](pstack/) | 含 `skills/` 与 `docs/` 的技能栈，详见其目录内 `README.md` |
| [`tdd`](tdd/) | 测试驱动开发：红-绿-重构，用于功能开发与缺陷修复 |
| [`write-feisu-doc`](write-feisu-doc/) | 把讨论、笔记、链接或代码资料整理成飞书文档，或按范围修改已有飞书文档 |

## 使用

将需要的 skill 目录复制或软链到 Agent 的 skills 目录即可，例如：

```bash
git clone https://github.com/SenpeWang/Skills.git
ln -s "$PWD/Skills/tdd" ~/.claude/skills/tdd
```

其他支持 `SKILL.md` 标准的工具（Codex、Cursor、Gemini CLI 等）按各自的 skills 目录放置。

## 目录约定

```
<skill-name>/
├── SKILL.md        # 入口：frontmatter + 工作流说明
├── references/     # 按需读取的参考资料（可选）
└── scripts/        # 辅助脚本（可选）
```

## 注意

- `lark/` 下的子模块同步自上游 [larksuite/cli](https://github.com/larksuite/cli)，其版权与许可归上游所有。
- 部分 skill（如 `coseg`、`lark`）含有作者本机环境的路径与约定，使用前请按自己的环境调整。
