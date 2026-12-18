---
name: lark
version: 1.0.0
description: "飞书 / Lark 全功能统一入口（基于 lark-cli）：认证授权、云文档(Docx)、知识库(Wiki)、电子表格(Sheets)、多维表格(Base)、幻灯片(Slides)、画板(Whiteboard)、Markdown、云空间(Drive)、即时通讯(IM)、日历(Calendar)、任务(Task)、审批(Approval)、会议/妙记(Meeting)、邮箱(Mail)、通讯录(Contact)、考勤(Attendance)、OKR、妙搭(Miaoda/Spark)、实时事件(Event)、工作流摘要及原生 OpenAPI。收到飞书/Lark 需求或含 /docx/、/wiki/、/sheets/、/base/、/slides/、/app/、/page/ 等路径的链接（含 doubao.com）时使用本 skill 做路由。"
metadata:
  requires:
    bins: ["lark-cli"]
---

# 飞书 / Lark 统一路由 Skill

本 skill 是 `lark-cli` 官方全套子技能的唯一顶层入口（上游仓库：<https://github.com/larksuite/cli/blob/main/README.zh.md>）。所有子模块文档位于当前目录的 `modules/` 下。

## 使用流程

1. **通用底座必读**：首次操作、涉及登录/鉴权、切换 `--as user` / `--as bot`、处理缺失 scope、触发高风险确认（exit 10）或查阅本机 WSL→Windows `lark-cli` 配置时，先读取 [`modules/lark-shared/SKILL.md`](modules/lark-shared/SKILL.md)。
2. **按需路由加载**：根据下方 URL 规则或业务模块表定位目标子模块，读取对应的 `modules/<module>/SKILL.md`（及其引用的 `references/` 文档）后再执行 `lark-cli` 命令。
3. **跨模块组合**：复杂任务可连续读取多个子模块（例如先用 `lark-drive` 搜索资源，再用 `lark-doc` / `lark-sheets` 编辑内容）。

## URL / 路径快速路由

> 路由依据是 URL 路径模式与 token，而非域名；遇到 `doubao.com` 的对应路径链接同样直接走对应模块，不回退到 WebFetch。

| URL 路径 / 特征 | 目标模块 |
|---|---|
| `/docx/` | `modules/lark-doc/SKILL.md` |
| `/wiki/` | 节点/空间管理：`modules/lark-wiki/SKILL.md`；正文读写：`modules/lark-doc/SKILL.md` |
| `/sheets/` | `modules/lark-sheets/SKILL.md` |
| `/base/` 或 BaseApp（多维表格应用模式） | `modules/lark-base/SKILL.md` |
| `/slides/` | `modules/lark-slides/SKILL.md` |
| `/app/app_xxx`、`/page/<token>`、`*.aiforce.cloud`（妙搭） | `modules/lark-apps/SKILL.md` |
| 云盘文件/文件夹链接、未知类型 URL、本地文件导入 | `modules/lark-drive/SKILL.md` |
| 妙记链接、`meeting_id`、`minute_token`、`vc-node-id` | `modules/lark-meeting/SKILL.md` |

## 模块路由表

### 认证与底座
| 模块 | 路径 | 适用场景 |
|---|---|---|
| `lark-shared` | `modules/lark-shared/SKILL.md` | 登录/登出/状态检查、user vs bot 身份、`--domain`/scope 权限、高风险确认、`_notice` 处理、本机 WSL 配置 |

### 文档、表格与知识库
| 模块 | 路径 | 适用场景 |
|---|---|---|
| `lark-doc` | `modules/lark-doc/SKILL.md` | 云文档（Docx / Wiki 正文）读取、创建、编辑、图片附件、思维笔记 |
| `lark-wiki` | `modules/lark-wiki/SKILL.md` | 知识空间、空间成员、节点层级管理与移动/复制 |
| `lark-drive` | `modules/lark-drive/SKILL.md` | 云空间文件/文件夹管理、搜索定位、上传下载、权限/评论/版本、本地文件导入 |
| `lark-sheets` | `modules/lark-sheets/SKILL.md` | 电子表格读写、公式、样式、图表、透视表、筛选、Excel/CSV 导入导出 |
| `lark-base` | `modules/lark-base/SKILL.md` | 多维表格（Base/bitable）建表、字段、记录、视图、公式、仪表盘、BaseApp |
| `lark-slides` | `modules/lark-slides/SKILL.md` | 幻灯片演示文稿与页面创建、读取、局部修改 |
| `lark-whiteboard` | `modules/lark-whiteboard/SKILL.md` | 云文档内画板查询、导出图片/节点、编辑画板内容 |
| `lark-markdown` | `modules/lark-markdown/SKILL.md` | 飞书原生 Markdown 文件查看、创建、上传、编辑与 diff |

### 沟通、日程与办公协同
| 模块 | 路径 | 适用场景 |
|---|---|---|
| `lark-im` | `modules/lark-im/SKILL.md` | 群聊/单聊消息收发、搜索记录、群成员、图片/文件收发、交互卡片与回调 |
| `lark-calendar` | `modules/lark-calendar/SKILL.md` | 日历日程查询/创建/更新、参会人、忙闲查询、会议室预定 |
| `lark-meeting` | `modules/lark-meeting/SKILL.md` | 视频会议记录、纪要/逐字稿/妙记、进行中会议实时问答与互动 |
| `lark-task` | `modules/lark-task/SKILL.md` | 待办任务、清单、子任务、协作成员、任务附件、任务智能体 |
| `lark-approval` | `modules/lark-approval/SKILL.md` | 审批待办/已办/实例查询、搜索审批定义并发起原生审批 |
| `lark-mail` | `modules/lark-mail/SKILL.md` | 飞书邮箱收发、草稿、搜索、文件夹、标签、收信规则 |
| `lark-contact` | `modules/lark-contact/SKILL.md` | 通讯录姓名/邮箱 ↔ `open_id` 互查、用户信息查询、机器人搜索 |
| `lark-attendance` | `modules/lark-attendance/SKILL.md` | 查询自己的考勤打卡记录 |
| `lark-okr` | `modules/lark-okr/SKILL.md` | OKR 周期、目标、关键结果、对齐关系与进展管理 |

### 应用、事件、工作流与扩展
| 模块 | 路径 | 适用场景 |
|---|---|---|
| `lark-apps` | `modules/lark-apps/SKILL.md` | 妙搭（Spark/Miaoda）应用开发、托管、创意设计、数据库、日志、自动化触发器 |
| `lark-event` | `modules/lark-event/SKILL.md` | 实时事件流监听/订阅（`lark-cli event consume`） |
| `lark-openapi-explorer` | `modules/lark-openapi-explorer/SKILL.md` | 探索并调用未被 CLI 封装的飞书原生 OpenAPI |
| `lark-skill-maker` | `modules/lark-skill-maker/SKILL.md` | 封装自定义 `lark-cli` 复用 Skill |
| `lark-workflow-meeting-summary` | `modules/lark-workflow-meeting-summary/SKILL.md` | 汇总指定时间范围的会议纪要并生成结构化报告 |
| `lark-workflow-standup-report` | `modules/lark-workflow-standup-report/SKILL.md` | 编排日程与未完成任务，生成每日/本周待办摘要 |

## 上游同步更新

上游技能目录由 `larksuite/cli` 维护，使用 `scripts/sync_from_upstream.sh` 同步至 `modules/`（自动保留 `lark-shared/SKILL.md` 末尾的本机 WSL 环境说明段）：

```bash
bash /home/sp/.agents/skills/lark/scripts/sync_from_upstream.sh
```
