"""Compare planned headings with a Feishu outline returned by lark-cli."""

import argparse
import difflib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


MARKDOWN_HEADING = re.compile(r"(#{1,9})[ \t]+(\S.*)")
DOCX_HEADING = re.compile("h[1-9]")
HEADING_NUMBER = r"[1-9][0-9]*(?:\.[1-9][0-9]*)*"


def read_plan(path):
    headings = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        match = MARKDOWN_HEADING.fullmatch(line.rstrip())
        if match is None:
            raise ValueError(f"标题清单第 {line_number} 行应使用 Markdown 标题")
        hashes, title = match.groups()
        headings.append((len(hashes), title))
    return headings


def read_outline(path, section_id):
    response = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(response, dict) or response.get("ok") is not True:
        raise ValueError("飞书目录读取未成功")
    document = response["data"]["document"]
    root = ET.fromstring(document["content"])
    outline = root if root.tag == "outline" else root.find("outline")
    if outline is None:
        raise ValueError("需要 docs +fetch --scope outline --doc-format xml 的完整 JSON")
    headings = [
        (int(block.tag[1]), "".join(block.itertext()).strip(), block.get("id"))
        for block in outline
        if DOCX_HEADING.fullmatch(block.tag)
    ]
    if section_id is None:
        return [(level, title) for level, title, _ in headings], None

    for index, (section_level, _, block_id) in enumerate(headings):
        if block_id == section_id:
            children = []
            for level, title, _ in headings[index + 1:]:
                if level <= section_level:
                    break
                children.append((level, title))
            return children, section_level + 1
    raise ValueError(f"飞书目录里找不到章节块 {section_id}")


def check_plan(headings, first_level, first_number):
    if not headings:
        return
    root_level = first_level if first_level is not None else headings[0][0]
    previous_level = root_level - 1
    counters = []
    chapter_prefix = []
    first_index = 1
    if first_number is not None:
        if re.fullmatch(HEADING_NUMBER, first_number) is None:
            raise ValueError("起始编号应使用 1 或 2.1 这样的格式")
        numbers = [int(part) for part in first_number.split(".")]
        chapter_prefix, first_index = numbers[:-1], numbers[-1]

    for level, title in headings:
        if level < root_level or level > previous_level + 1:
            raise ValueError(f"h{level} 标题「{title}」的层级不连续")
        previous_level = level
        if first_number is None:
            continue
        depth = level - root_level
        if depth == len(counters):
            counters.append(first_index if depth == 0 else 1)
        else:
            counters = counters[:depth + 1]
            counters[-1] += 1
        number = ".".join(str(part) for part in chapter_prefix + counters)
        title_parts = title.split(maxsplit=1)
        if len(title_parts) != 2 or title_parts[0] != number:
            raise ValueError(f"标题「{title}」应使用编号 {number} 并写出主题")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="仅含 Markdown 标题的写前清单")
    parser.add_argument("outline", type=Path, help="飞书 XML 目录的完整 JSON 响应")
    parser.add_argument("--under-block", help="指定上级标题的块 ID，核对其全部下级标题")
    parser.add_argument("--first-number", help="为连续编号组指定起始编号，如 1 或 2.1")
    args = parser.parse_args()

    try:
        planned = read_plan(args.plan)
        actual, first_level = read_outline(args.outline, args.under_block)
        check_plan(planned, first_level, args.first_number)
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as error:
        print(error, file=sys.stderr)
        return 1

    if planned == actual:
        print(f"飞书目录通过检查，共 {len(actual)} 个标题。")
        return 0

    planned_lines = [f"{'#' * level} {title}" for level, title in planned]
    actual_lines = [f"{'#' * level} {title}" for level, title in actual]
    diff = difflib.unified_diff(planned_lines, actual_lines, "写前清单", "飞书目录", lineterm="")
    print("\n".join(diff), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
