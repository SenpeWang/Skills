#!/usr/bin/env bash
# Sync official lark-* skills from https://github.com/larksuite/cli into
# /home/sp/.agents/skills/lark/modules/ while preserving local WSL notes in
# lark-shared/SKILL.md.

set -euo pipefail

REPO_URL="https://github.com/larksuite/cli.git"
SKILL_ROOT="/home/sp/.agents/skills/lark"
MODULES_DIR="${SKILL_ROOT}/modules"
SHARED_SKILL="${MODULES_DIR}/lark-shared/SKILL.md"
LOCAL_SECTION_MARKER="## 本机环境（WSL → Windows 侧 lark-cli）"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "${TMP_DIR}"' EXIT

LOCAL_SECTION=""
if [[ -f "${SHARED_SKILL}" ]] && grep -qF "${LOCAL_SECTION_MARKER}" "${SHARED_SKILL}"; then
  LOCAL_SECTION="$(awk -v marker="${LOCAL_SECTION_MARKER}" 'index($0, marker) {found=1} found {print}' "${SHARED_SKILL}")"
fi

echo "Fetching skills/ from ${REPO_URL}..."
git clone --depth 1 --filter=blob:none --sparse "${REPO_URL}" "${TMP_DIR}/cli" >/dev/null
git -C "${TMP_DIR}/cli" sparse-checkout set skills >/dev/null

mkdir -p "${MODULES_DIR}"
for src in "${TMP_DIR}/cli/skills"/lark-*; do
  [[ -d "${src}" ]] || continue
  name="$(basename "${src}")"
  rm -rf "${MODULES_DIR:?}/${name}"
  cp -a "${src}" "${MODULES_DIR}/${name}"
done

if [[ -n "${LOCAL_SECTION}" && -f "${SHARED_SKILL}" ]]; then
  if ! grep -qF "${LOCAL_SECTION_MARKER}" "${SHARED_SKILL}"; then
    printf '\n%s\n' "${LOCAL_SECTION}" >> "${SHARED_SKILL}"
  fi
fi

echo "Synced $(find "${MODULES_DIR}" -mindepth 1 -maxdepth 1 -type d -name 'lark-*' | wc -l) lark-* modules into ${MODULES_DIR}."
