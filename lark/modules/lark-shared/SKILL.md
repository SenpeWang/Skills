---
name: lark-shared
version: 1.2.0
description: "Use for lark-cli setup/auth tasks: auth login/status/logout, user vs bot identity, business-domain permissions (--domain, including all/docs/drive), missing scopes, revoking authorization, or handling _notice JSON."
metadata:
  requires:
    bins: ["lark-cli"]
---

# lark-cli 共享规则

所有 `lark-*` skill 共享的底座：身份、认证、输出契约与高风险操作。

## 通用准则

1. **调用前先确认用法**：执行前读对应 reference 或跑 `--help`，别猜 flag 盲调。

2. **身份决定你代表谁操作**：`--as user` 代表用户本人（能看到、也能操作其日历、云空间/云盘/云存储等个人资源），`--as bot` 代表应用自己，应用级操作，只能访问bot自己的资源，bot 查用户资源会返回空成功而非报错。动手前先搞清楚身份`identity`。身份模型和权限管理 → [`lark-shared-identity-and-permissions.md`](references/lark-shared-identity-and-permissions.md)。

3. **授权 / 配置类 URL 必须配二维码**：当命令输出 `verification_url`、`verification_uri_complete`、`console_url` 等 URL 字段时，必须用 `lark-cli auth qrcode` 生成并在回复中展示，URL 在前二维码在后；优先生成 PNG（`--output`），仅当用户明确要求时才使用 ASCII（`--ascii`）。URL 原样转发——不编解码、不加标点、不重拼 query，二维码和链接请一起展示给用户。

4. **`--format json`（默认）下，判断成功用 `ok == true`（或进程退出码 0），不要用 `code == 0`**：成功信封没有顶层 `code` / `msg` 字段，`code` 只出现在错误信封的 `error` 内。按 OpenAPI 老格式 `{"code": 0, "msg": "ok"}`判断会把所有成功调用误判为失败——封装写入类命令时尤其危险。JSON 输出契约 → [`lark-shared-output-contract.md`](references/lark-shared-output-contract.md)。


## 安全规则

1. **禁止输出密钥**（appSecret、accessToken等）到终端明文。

2. **写入/删除操作前必须确认用户意图**。

3. 目标命令支持 `--dry-run` 时，用 `--dry-run` 预览危险请求。

4. **退出码 10 是高风险确认门禁（`risk: "high-risk-write"`），不是错误**：停下 → **向用户确认**（展示 `action`、`risk` 和关键参数）→ 取得**用户显式同意**后，将 `hint` 指出的确认 flag **追加到你原始 argv 的末尾**后重试；**绝不**静默加确认 flag 绕过 → [`lark-shared-high-risk-approval.md`](references/lark-shared-high-risk-approval.md)。

5. **文件路径只接受相对路径**：`--file`、`--output`、`--output-dir`、`@file` 等路径参数只接受 cwd 下的相对路径，传绝对路径会报 `unsafe file path`。数据输入（`@file`、大 JSON）优先用 stdin 传入，避免路径和转义问题。


## Reference 强触发索引

命中任一触发条件时，**MUST 在执行下一步前读取对应 reference**。命中多条时按表中顺序读取，同一reference只读取一次。

| 强触发条件（命中任一即必读） | Reference |
|---|---|
| 查看自己是谁(user/bot)、获取当前身份详细字段信息、身份诊断、`--as`选择逻辑、身份延续、登录态、认证、scope、授权和权限管理、`missing_scopes` 或 `console_url`、Agent 准备发起或完成 `auth login` | [`lark-shared-identity-and-permissions.md`](references/lark-shared-identity-and-permissions.md) |
| 需要依赖 JSON 输出契约判断成功 / 失败、读取 stdout / stderr，或为命令编写脚本与封装 | [`lark-shared-output-contract.md`](references/lark-shared-output-contract.md) |
| 准备执行high-risk-write(高风险操作)、判断命令风险等级、遇到退出码 exit 10、`confirmation_required`、确认后重试 | [`lark-shared-high-risk-approval.md`](references/lark-shared-high-risk-approval.md) |
| 首次使用CLI需运行 `lark-cli config init` 完成应用配置、或 CLI 明确提示 `config init --new` | [`lark-shared-config-init.md`](references/lark-shared-config-init.md) |
| 用户询问 notice、CLI版本更新、或输出含 `_notice`（升级 / skills 落后 / 废弃命令提示）| [`lark-shared-update-notice.md`](references/lark-shared-update-notice.md) |

## 本机环境（WSL → Windows 侧 lark-cli）

- **入口**：`~/.local/bin/lark-cli` 是 bash 包装，转发到 Windows 侧 `/mnt/e/TraeSOLOData/.trae-cn/plugins/trae-remote-official/lark/1.0.8/bin/lark-cli.exe`。已软链到 `/usr/local/bin/lark-cli`，任意 shell（含非登录 shell、脚本、`bash -c`）都能直接 `lark-cli ...`；`--file` / `--output` / `@file` 等路径参数用 cwd 相对路径。
- **配置**：`C:\Users\84373\.lark-cli\config.json`（app `cli_ab8c16078c7bdbcd`，brand `feishu`，profile 同名），令牌走 Windows 凭据管理器（DPoP）。
- **登录态自检**：`lark-cli auth status` → 看 `identities.user.tokenStatus` / `expiresAt` / `refreshExpiresAt`。带 `offline_access` 时会自动用 refresh token 续期，无需人工介入。
- **首次接入 / 换应用**：
  1. `lark-cli config init --force-init --new`（后台跑；阻塞并打印 `https://open.feishu.cn/page/cli?user_code=...`，让用户扫码或点开完成“配置应用”）。
  2. `lark-login.sh drive,docs,wiki` → 打印 `AUTHORIZE_URL` / `DEVICE_CODE` / `QR_FILE`；URL 放前面、PNG 二维码放下面发给用户。
  3. 用户确认后 `lark-login.sh --complete '<DEVICE_CODE>'`。
  脚本：`~/.local/bin/lark-login.sh`（= `auth login --no-wait --json` + `auth qrcode` + device-code 收尾）。300 秒内有效，过期就重新发起。
- **不要依赖** `LARKSUITE_CLI_USER_ACCESS_TOKEN`（Trae 会话注入的临时 token，约 2 小时过期且无 refresh；`~/.config/lark-cli/env` 里的旧值已作废）。CLI 实际以 `config.json` + 本地凭据为准。
- 本构建的 `config init` / `auth login` / `auth status` / `auth qrcode` 均可用（旧笔记里“本构建不支持”的说法已过时）。
- **全套 lark-\* 技能已安装**到 `~/.agents/skills/` 与 `C:\Users\84373\.agents\skills\`（approval / apps / attendance / base / calendar / contact / doc / drive / event / im / mail / markdown / meeting / minutes / note / okr / openapi-explorer / shared / sheets / skill-maker / slides / task / vc / vc-agent / whiteboard / wiki / workflow×2，共 28 个），`../lark-xxx/` 跨技能引用可直接解析。插件内置原版仍可用 `lark-cli skills read <skill> [相对路径]` 读取对照，例如 `lark-cli skills read lark-drive references/lark-drive-pull.md`。
- **两份副本要同步**：本机同时存在 WSL `~/.agents/skills` 与 Windows `C:\Users\84373\.agents\skills`，改完任一份都要复制到另一份。
