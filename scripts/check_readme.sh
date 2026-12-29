#!/usr/bin/env bash
# 校验根目录 README.md 的「目录」表与仓库内的 skill 目录一致。
#
# 规则：
#   1. 根目录下每个非隐藏目录（除 scripts/ 外）都必须在 README 表格中出现；
#   2. README 表格中的每一行都必须对应真实存在的目录；
#   3. 表格行的链接目标必须与 skill 名一致。
set -euo pipefail
cd "$(dirname "$0")/.."

dirs=$(find . -mindepth 1 -maxdepth 1 -type d -not -name '.*' -not -name scripts -printf '%f\n' | LC_ALL=C sort)
rows=$(grep -oP '^\| \[`\K[^`]+(?=`\]\([^)]*\))' README.md | LC_ALL=C sort)

status=0
if ! diff_out=$(diff <(echo "$dirs") <(echo "$rows")); then
  echo "README 目录表与仓库目录不一致 (< 仅在目录中, > 仅在 README 中):"
  echo "$diff_out"
  status=1
fi

while IFS= read -r name; do
  if ! grep -qF "| [\`$name\`]($name/) |" README.md; then
    echo "README 中 '$name' 的链接目标应为 ($name/)"
    status=1
  fi
done <<< "$rows"

[ "$status" -eq 0 ] && echo "README 与 skill 目录一致 ($(echo "$dirs" | wc -l) 项)"
exit "$status"
