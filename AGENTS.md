# AGENTS.md

## 维护约定

- 新增、删除、重命名 skill，或修改某个 skill 的 `description`（触发条件）时，必须在同一次提交中同步更新根目录 `README.md` 的「目录」表。
- 目录表每行格式：`` | [`<skill-name>`](<skill-name>/) | <一句话说明> | ``，说明与该 skill `SKILL.md` frontmatter 的 `description` 保持一致，按名称字母序排列。
- 仅修改 skill 内部实现细节（不影响用途与触发条件）时，不需要改 `README.md`。
- 提交前自查：`diff <(ls -d */ | tr -d /) <(grep -oP '^\| \[`\K[^`]+' README.md)` 应无输出（`.git` 等隐藏目录不计）。
- 提交遵循 Conventional Commits；推送前先询问 Senpe。
