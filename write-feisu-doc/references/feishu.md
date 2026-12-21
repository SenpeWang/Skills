# 飞书文档操作

## 定位和更新

按当前 CLI 的文档命令准备写入。新建时读取 `~/.agents/skills/lark/modules/lark-doc/references/lark-doc-create-workflow.md` 了解草稿检查，按实际内容选组件和格式。用户给出现有文档时，用 `+fetch` 确认标题、目录和目标块再改。写后检查返回的警告并回读目标内容。已创建文档中的局部问题在原文档内修复。记录飞书返回的文档或章节链接。

用已授权的 `lark-cli` 读取目录，找到目标标题的块 ID，再取该节正文和当前 revision。以下变量取自本次回读，`feishu_target` 指实际要替换的块。

```bash
lark-cli docs +fetch --as user --doc "$feishu_doc" \
  --scope section --start-block-id "$feishu_heading" --detail full --doc-format xml
lark-cli docs +update --as user --doc "$feishu_doc" \
  --command block_replace --block-id "$feishu_target" --revision-id "$feishu_revision" \
  --doc-format xml --content '@./revision.xml'
```

新增用 `block_insert_after`。替换连续的同级块时，起止 ID 均在替换范围内。结构变更后重新取 ID 和 revision，再进行下一次写入。写入结果不明确时，先回读再决定是否重试。新建用 `docs +create`。整篇覆盖仅用于用户明确指定的全文替换，先核对图片、附件、引用和评论。XML 基础与扩展控件语法见 `~/.agents/skills/lark/modules/lark-doc/references/lark-doc-xml.md` 与 `lark-doc-xml-extended-blocks.md`。

## 标题目录检查

写前把定稿标题逐行保存为 `titles.md`，保留 Markdown 层级，如 `### 工具接口与执行`。写后保存目录的完整 JSON，由脚本比对。下例核对一个二级标题下的小节，最深读到三级，按实际目录调整 `--max-depth`。

```bash
lark-cli docs +fetch --as user --doc "$feishu_doc" \
  --scope outline --max-depth 3 --detail with-ids --doc-format xml > outline.json
python3 "$feishu_skill/scripts/check_outline.py" titles.md outline.json \
  --under-block "$feishu_heading"
```

`feishu_skill` 是本 Skill 的目录。`--under-block` 只检查指定标题的全部下级，全篇检查时省略。需要核对阿拉伯数字连续编号时，才加 `--first-number` 指定起始编号，例如 `1` 或 `2.1`。按差异修正本次改稿范围内的标题，再回读。

## 思维导图

先按正文梳理模块名称和分支。用简短的常用词或原有术语写在节点上，明确父子关系。相关章节的 XML 中，标题下第一个正文块使用 Mermaid 画板。正文说明图中关系和成立的条件。

```xml
<h2>上下文管理</h2>
<whiteboard type="mermaid">mindmap
  root((上下文管理))
    来源
    装配
    释放
</whiteboard>
```

标题层级沿用文档实际结构。写入前查阅 `~/.agents/skills/lark/modules/lark-doc/references/lark-doc-whiteboard.md` 核对语法。更新已有模块时按实际范围检查原导图，图的内容需要随正文改动时将其纳入同一次授权范围。

写后按目录找到模块标题的块 ID，通过 `docs +fetch --scope section` 确认标题紧接画板。根据回读的画板 token 用 `whiteboard +export --output-type preview` 检查标签、内容和裁切。无法确认画板时说明具体章节及待核实事项。

## SVG 画板

准备带 `viewBox` 的自包含 SVG。标签用独立的 `<text>`，图形和连线使用相应元素，为中文标签留出宽度。**图内所有 `<text>` 字号不得小于 `20px`**（正文/标注/注记 `>= 20px`，卡片标题 `24px～28px`，主标题 `34px～40px`）；箭头用 `<polygon>` 手绘，避免使用 `<marker>`。把 SVG 存在当前工作目录或内联写入 `<whiteboard type="svg">`，随后写图注。

```xml
<whiteboard type="svg" path="@./scores.svg"></whiteboard>
<p>图 1　服务器评分中两项指标的权重。</p>
```

回读目标节，取画板的 token，导出原生节点和预览。

```bash
lark-cli whiteboard +export --as user --whiteboard-token "$board_token" \
  --output-type raw --output ./board-nodes.json
lark-cli whiteboard +export --as user --whiteboard-token "$board_token" \
  --output-type preview --output ./board-preview
```

核对标签、图形和连线能分别编辑，按正文宽度查看文字和刻度。替换旧图时，确认新画板、图注和来源完整后再移除旧图。交付矢量文件用 `--output-type svg`。修改已有画板时查阅 `~/.agents/skills/lark/modules/lark-whiteboard/SKILL.md` 更新原生节点。
