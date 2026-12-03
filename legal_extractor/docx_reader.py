"""Read the ordered, text-bearing parts of an OOXML document without Word.

The original DOCX remains authoritative. Block/cell/paragraph IDs are stable
within a particular file and all body paragraphs and tables are retained.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS = {"w": W, "r": R, "m": M, "rel": REL}


def q(name: str) -> str:
    return f"{{{W}}}{name}"


def val(element: ET.Element | None, default: str = "") -> str:
    return element.get(q("val"), default) if element is not None else default


def roman(value: int) -> str:
    pairs = ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
             (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
             (5, "V"), (4, "IV"), (1, "I"))
    result = ""
    for number, letters in pairs:
        count, value = divmod(value, number)
        result += letters * count
    return result


def number_text(value: int, fmt: str) -> str | None:
    if fmt in ("decimal", "decimalZero"):
        return str(value).zfill(2) if fmt == "decimalZero" else str(value)
    if fmt in ("upperRoman", "lowerRoman"):
        result = roman(value)
        return result.lower() if fmt == "lowerRoman" else result
    if fmt in ("upperLetter", "lowerLetter"):
        result = ""
        while value > 0:
            value, remainder = divmod(value - 1, 26)
            result = chr(65 + remainder) + result
        return result.lower() if fmt == "lowerLetter" else result
    return None


class Numbering:
    def __init__(self, archive: ZipFile):
        self.nums: dict[str, dict[int, dict[str, str]]] = {}
        self.counters: dict[tuple[str, int], int] = {}
        self.styles: dict[str, tuple[str, int]] = {}
        if "word/styles.xml" in archive.namelist():
            styles = ET.fromstring(archive.read("word/styles.xml"))
            for style in styles.findall("w:style", NS):
                numpr = style.find("w:pPr/w:numPr", NS)
                if numpr is not None:
                    self.styles[style.get(q("styleId"), "")] = (
                        val(numpr.find("w:numId", NS)), int(val(numpr.find("w:ilvl", NS), "0")))
        if "word/numbering.xml" not in archive.namelist():
            return
        root = ET.fromstring(archive.read("word/numbering.xml"))
        abstracts = {}
        for abstract in root.findall("w:abstractNum", NS):
            levels = {}
            for lvl in abstract.findall("w:lvl", NS):
                levels[int(lvl.get(q("ilvl"), "0"))] = self._level(lvl)
            abstracts[abstract.get(q("abstractNumId"), "")] = levels
        for num in root.findall("w:num", NS):
            num_id = num.get(q("numId"), "")
            levels = {i: dict(x) for i, x in abstracts.get(val(num.find("w:abstractNumId", NS)), {}).items()}
            for override in num.findall("w:lvlOverride", NS):
                level = int(override.get(q("ilvl"), "0"))
                nested = override.find("w:lvl", NS)
                if nested is not None:
                    levels[level] = self._level(nested)
                start = override.find("w:startOverride", NS)
                if start is not None:
                    levels.setdefault(level, {})["start"] = val(start, "1")
            self.nums[num_id] = levels

    @staticmethod
    def _level(lvl: ET.Element) -> dict[str, str]:
        return {"start": val(lvl.find("w:start", NS), "1"),
                "format": val(lvl.find("w:numFmt", NS), "decimal"),
                "pattern": val(lvl.find("w:lvlText", NS), "%1.")}

    def label(self, paragraph: ET.Element) -> dict | None:
        numpr = paragraph.find("w:pPr/w:numPr", NS)
        style = val(paragraph.find("w:pPr/w:pStyle", NS))
        if numpr is not None:
            num_id = val(numpr.find("w:numId", NS))
            level = int(val(numpr.find("w:ilvl", NS), "0"))
        elif style in self.styles:
            num_id, level = self.styles[style]
        else:
            return None
        if not num_id or num_id == "0":
            return None
        definition = self.nums.get(num_id, {}).get(level)
        if not definition:
            return {"num_id": num_id, "level": level, "label": None, "warning": "numbering_definition_missing"}
        key = (num_id, level)
        self.counters[key] = self.counters.get(key, int(definition.get("start", "1")) - 1) + 1
        for other in list(self.counters):
            if other[0] == num_id and other[1] > level:
                del self.counters[other]
        pattern = definition.get("pattern", "%1.")
        unsupported = False
        for idx in range(1, 10):
            if f"%{idx}" not in pattern:
                continue
            ancestor = self.nums.get(num_id, {}).get(idx - 1, {})
            value = self.counters.get((num_id, idx - 1), int(ancestor.get("start", "1")))
            rendered = number_text(value, ancestor.get("format", "decimal"))
            if rendered is None:
                unsupported = True
            else:
                pattern = pattern.replace(f"%{idx}", rendered)
        if definition.get("format") == "bullet":
            pattern = definition.get("pattern", "•")
        return {"num_id": num_id, "level": level, "format": definition.get("format"),
                "label": None if unsupported else pattern,
                **({"warning": "unsupported_numbering_format"} if unsupported else {})}


def paragraph_text(element: ET.Element) -> str:
    parts: list[str] = []

    def line_break() -> None:
        if parts and not parts[-1].endswith("\n"):
            parts.append("\n")

    def visit(node: ET.Element) -> None:
        if node.tag == q("del") or node.tag == q("moveFrom"):
            return
        if node.tag == f"{{{MC}}}AlternateContent":
            # Choice and Fallback hold the same content (e.g. a text box as
            # DrawingML and as VML). Reading both duplicates its text.
            branch = node.find(f"{{{MC}}}Choice")
            if branch is None:
                branch = node.find(f"{{{MC}}}Fallback")
            if branch is not None:
                visit(branch)
            return
        if node.tag == q("txbxContent"):
            # Keep text-box paragraphs apart from each other and the host text.
            for child in node:
                line_break()
                visit(child)
            line_break()
            return
        if node.tag in (q("t"), f"{{{M}}}t"):
            parts.append(node.text or "")
        elif node.tag == q("tab"):
            parts.append("\t")
        elif node.tag in (q("br"), q("cr")):
            parts.append("\n")
        else:
            for child in node:
                visit(child)
    visit(element)
    return "".join(parts)


def relationships(archive: ZipFile) -> dict[str, dict]:
    path = "word/_rels/document.xml.rels"
    if path not in archive.namelist():
        return {}
    root = ET.fromstring(archive.read(path))
    return {x.get("Id", ""): {"target": x.get("Target", ""), "type": x.get("Type", ""),
                              "external": x.get("TargetMode") == "External"}
            for x in root}


def image_refs(element: ET.Element, rels: dict[str, dict]) -> list[dict]:
    ids: list[str] = []
    for node in element.iter():
        for name, value in node.attrib.items():
            if name in (f"{{{R}}}embed", f"{{{R}}}link", f"{{{R}}}id"):
                rel = rels.get(value, {})
                if rel.get("type", "").endswith("/image") and value not in ids:
                    ids.append(value)
    return [{"relationship_id": i, **rels[i]} for i in ids]


def read_docx(path: Path, assets_dir: Path) -> dict:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with ZipFile(path) as archive:
        rels = relationships(archive)
        numbering = Numbering(archive)
        warnings: list[dict] = []

        def paragraph(element: ET.Element, block_id: str) -> dict:
            obj = {"id": block_id, "type": "paragraph", "text": paragraph_text(element),
                   "style": val(element.find("w:pPr/w:pStyle", NS)) or None,
                   "numbering": numbering.label(element), "images": image_refs(element, rels),
                   "footnote_ids": [x.get(q("id")) for x in element.findall(".//w:footnoteReference", NS)],
                   "endnote_ids": [x.get(q("id")) for x in element.findall(".//w:endnoteReference", NS)]}
            if obj["numbering"] and obj["numbering"].get("warning"):
                warnings.append({"code": obj["numbering"]["warning"], "block_id": block_id})
            if element.find(".//w:del", NS) is not None:
                warnings.append({"code": "tracked_deletion_omitted_from_current_text", "block_id": block_id})
            return obj

        def table(element: ET.Element, block_id: str) -> dict:
            rows = []
            for row_index, row in enumerate(element.findall("w:tr", NS)):
                cells = []
                before = int(val(row.find("w:trPr/w:gridBefore", NS), "0"))
                grid_column = before
                for cell_index, cell in enumerate(row.findall("w:tc", NS)):
                    cell_id = f"{block_id}/r{row_index}/c{cell_index}"
                    span = int(val(cell.find("w:tcPr/w:gridSpan", NS), "1"))
                    merge = cell.find("w:tcPr/w:vMerge", NS)
                    children = []
                    for child in cell:
                        if child.tag == q("p"):
                            children.append(paragraph(child, f"{cell_id}/p{len(children)}"))
                        elif child.tag == q("tbl"):
                            children.append(table(child, f"{cell_id}/t{len(children)}"))
                    cells.append({"id": cell_id, "grid_column": grid_column, "grid_span": span,
                                  "vertical_merge": None if merge is None else val(merge, "continue"),
                                  "blocks": children})
                    grid_column += span
                rows.append({"index": row_index, "grid_before": before, "cells": cells})
            return {"id": block_id, "type": "table", "rows": rows}

        root = ET.fromstring(archive.read("word/document.xml"))
        body = root.find("w:body", NS)
        if body is None:
            raise ValueError(f"DOCX không có word/document.xml/body: {path}")
        blocks = []
        for position, element in enumerate(body):
            block_id = f"b{position:06d}"
            if element.tag == q("p"):
                blocks.append(paragraph(element, block_id))
            elif element.tag == q("tbl"):
                blocks.append(table(element, block_id))
            elif element.tag not in (q("sectPr"), q("bookmarkStart"), q("bookmarkEnd")):
                warnings.append({"code": "unsupported_body_element", "block_id": block_id,
                                 "tag": element.tag})

        assets = []
        for member in archive.namelist():
            if member.startswith("word/media/") and not member.endswith("/"):
                content = archive.read(member)
                filename = PurePosixPath(member).name
                assets_dir.mkdir(parents=True, exist_ok=True)
                (assets_dir / filename).write_bytes(content)
                assets.append({"source_part": member, "file": f"assets/{filename}",
                               "sha256": hashlib.sha256(content).hexdigest(), "bytes": len(content)})

        notes = {}
        for kind in ("footnotes", "endnotes"):
            member = f"word/{kind}.xml"
            if member in archive.namelist():
                note_root = ET.fromstring(archive.read(member))
                single = kind[:-1]
                notes[kind] = [{"id": item.get(q("id")), "text": "\n".join(
                    paragraph_text(p) for p in item.findall(".//w:p", NS))}
                    for item in note_root.findall(f"w:{single}", NS)
                    if not item.get(q("type"))]
        return {"source": {"filename": path.name, "sha256": digest, "format": "docx"},
                "blocks": blocks, "assets": assets, "notes": notes, "warnings": warnings}


def iter_paragraphs(block: dict):
    if block["type"] == "paragraph":
        yield block
    elif block["type"] == "table":
        for row in block["rows"]:
            for cell in row["cells"]:
                for child in cell["blocks"]:
                    yield from iter_paragraphs(child)


def displayed_text(block: dict) -> str:
    text = block["text"]
    number = block.get("numbering")
    if number and number.get("label") and not re.match(r"^\s*(?:\d+[.\)]|[a-zđ]\d*\))\s", text, re.I):
        return f"{number['label']} {text}"
    return text
