"""Build legal units over ordered source blocks, preserving the source layer."""
from __future__ import annotations

import re
from .docx_reader import displayed_text, iter_paragraphs

HEADER = re.compile(r"^\s*(Phần|Chương|Tiểu\s+mục|Mục)\s+([IVXLCDM]+|\d+[A-Za-z]?)\s*(?:[.:]\s*(.*))?$", re.I)
ARTICLE = re.compile(r"^\s*Điều\s+(\d+[A-Za-z]?)\s*[.:]\s*(.*)$", re.I | re.S)
CLAUSE = re.compile(r"^\s*(\d+[A-Za-z]?)\s*\.\s+(\S.*)$", re.S)
POINT = re.compile(r"^\s*([a-zđ]\d*)\s*\)\s+(\S.*)$", re.I | re.S)
ANNEX = re.compile(r"^\s*Phụ\s+lục\s+(?:số\s+)?([IVXLCDM]+|\d+[A-Za-z]?)\s*(?:[.:]\s*(.*))?$", re.I)
UNNUMBERED_ANNEX = re.compile(r"^\s*Phụ\s+lục\s*$", re.I)
FORM = re.compile(r"^\s*(?:Mẫu\s+số\s+\S+|BIỂU\s+MẪU\s*$)", re.I)
ANNEX_HEADING = re.compile(r"^\s*(?:[IVXLCDM]+[.]|[A-ZĐ][.]|\d+(?:\.\d+)*[.]|[a-zđ]\))\s+\S", re.I)
PLACEHOLDER = re.compile(r"(?:\.{3,}|…{2,}|_{3,}|\(\d+\))")
CONDITION = re.compile(r"\b(?:trường hợp|điều kiện|áp dụng|phải|chỉ được|không được|khi|nếu|trừ)\b", re.I)
NOTE = re.compile(r"^\s*(?:ghi\s+chú|chú\s+thích|hướng\s+dẫn|lưu\s+ý)\s*[:.]", re.I)
QUOTED_PROVISION = re.compile(r"^\s*“\s*(?:Điều\s+\d+|\d+[a-z]?[.)]|[a-zđ]\d*\))", re.I)
PROMULGATION = re.compile(r"^\s*(?:Luật|Nghị\s+quyết)\s+này\s+được\s+Quốc\s+hội\b.*\bthông\s+qua\b", re.I | re.S)
# Văn bản hợp nhất của Văn phòng Quốc hội ký "CHỦ NHIỆM" dưới dòng "XÁC THỰC VĂN BẢN HỢP NHẤT".
SIGNATURE = re.compile(r"\b(?:TM\.\s*CHÍNH\s+PHỦ|CHỦ\s+TỊCH\s+QUỐC\s+HỘI|BỘ\s+TRƯỞNG|XÁC\s+THỰC\s+VĂN\s+BẢN\s+HỢP\s+NHẤT)\b",
                       re.I)
MEASUREMENT = re.compile(
    r"(?<!\w)(?:[<>≤≥]\s*)?\d+(?:[.,]\d+)?(?:\s*(?:÷|–|-|đến)\s*\d+(?:[.,]\d+)?)?"
    r"\s*(?:km/h|vòng/phút|lần/phút|mm|cm|km|mét|m|kW|W|cd|dB|Hz|kg|phút|giây)(?!\w)", re.I)


def _title(blocks: list[dict], start: int) -> str:
    found = []
    for block in blocks[start + 1:start + 10]:
        if block["type"] != "paragraph":
            break
        text = block["text"].strip()
        if not text:
            continue
        text = re.split(r"\(\s*(?:Kèm|Ban hành)\s+theo", text, flags=re.I)[0].strip()
        if not text or CLAUSE.match(text) or POINT.match(text) or ANNEX.match(text):
            break
        if len(text) > 250:
            break
        found.append(text)
        if len(found) == 3:
            break
    return " ".join(found)


def _is_upper(text: str) -> bool:
    return any(c.isalpha() for c in text) and text == text.upper()


def _continues_heading(title: str, text: str) -> bool:
    """A wrapped part/chapter/section title: another short upper-case line."""
    return (_is_upper(title) and _is_upper(text) and len(text) <= 250 and len(title) <= 600
            and not (ARTICLE.match(text) or HEADER.match(text) or ANNEX.match(text)
                     or CLAUSE.match(text) or POINT.match(text)))


def _annex_kinds(title: str) -> list[str]:
    kinds = []
    if re.search(r"kỹ\s+thuật|quy\s+chuẩn|mẫu\s+biển\s+xe", title, re.I):
        kinds.append("technical_specification")
    if re.search(r"biểu\s+mẫu|\bmẫu\b|biên\s+bản|báo\s+cáo|sổ\s+theo\s+dõi", title, re.I):
        if not re.search(r"mẫu\s+biển\s+xe", title, re.I):
            kinds.append("form")
    if re.search(r"danh\s+mục|danh\s+sách", title, re.I):
        kinds.append("catalog")
    if re.search(r"phân\s+loại|bảng\s+phân", title, re.I):
        kinds.append("classification")
    return kinds or ["other"]


def _file_annex_heading(blocks: list[dict]) -> tuple[str | None, str]:
    """Find an unnumbered heading and its title, including inside a table."""
    paragraphs = [para for block in blocks[:25] for para in iter_paragraphs(block)]
    for index, para in enumerate(paragraphs):
        if not UNNUMBERED_ANNEX.match(para["text"]):
            continue
        title = []
        for following in paragraphs[index + 1:]:
            text = following["text"].strip()
            if not text:
                continue
            if (re.match(r"^\(?\s*(?:Kèm|Ban hành)\s+theo\b", text, re.I)
                    or FORM.match(text) or ANNEX.match(text) or len(text) > 250):
                break
            title.append(text)
            if len(title) == 3:
                break
        return para["id"], " ".join(title)
    return None, ""


def build_structure(document: dict) -> dict:
    nodes: list[dict] = []
    lookup: dict[str, dict] = {}
    owners: dict[str, str] = {}
    warnings: list[dict] = []
    def add(node_id: str, kind: str, parent: str | None, number: str | None = None,
            title: str = "", heading_block: str | None = None) -> dict:
        base = node_id
        suffix = 2
        while node_id in lookup:
            node_id = f"{base}~{suffix}"
            suffix += 1
        if node_id != base:
            warnings.append({"code": "duplicate_legal_identifier", "id": base, "block_id": heading_block})
        obj = {"id": node_id, "kind": kind, "number": number, "title": title,
               "parent_id": parent, "heading_block_id": heading_block, "block_ids": []}
        nodes.append(obj)
        lookup[node_id] = obj
        return obj

    root = add("document", "document", None)
    preamble = add("preamble", "preamble", root["id"])
    part = chapter = section = subsection = article = clause = point = annex = closing = None
    current = preamble
    pending_title = None
    title_continues = False
    quotation_balance = 0
    body = document["blocks"]

    # A separately named appendix may start with a table or have no numbered
    # "Phụ lục" heading. Keep it as one unnumbered unit rather than inventing
    # a legal number. Numbered top-level headings keep their existing parsing.
    has_numbered_annex = any(
        block["type"] == "paragraph" and ANNEX.match(displayed_text(block).strip())
        for block in body)
    if document.get("source", {}).get("role") == "annex" and not has_numbered_annex:
        heading, title = _file_annex_heading(body)
        annex = add("annex:file", "annex", root["id"], title=title, heading_block=heading)
        annex.update({"categories": _annex_kinds(title), "sections": [], "forms": [],
                      "form_groups": [], "tables": [], "field_candidates": [], "conditions": [],
                      "notes": [], "technical_measurements": [], "catalog_items": []})
        current = annex

    def assign(block: dict, node: dict):
        node["block_ids"].append(block["id"])
        owners[block["id"]] = node["id"]
        for para in iter_paragraphs(block):
            owners[para["id"]] = node["id"]

    for index, block in enumerate(body):
        text = displayed_text(block).strip() if block["type"] == "paragraph" else ""
        if not text and block["type"] == "paragraph":
            assign(block, current)
            continue
        if match := ANNEX.match(text):
            # A standalone heading starts an appendix. References such as
            # "1. Phụ lục I: ..." remain inside their article.
            num = match.group(1).upper()
            title = (match.group(2) or "").strip() or _title(body, index)
            annex = add(f"annex:{num}", "annex", root["id"], num, title, block["id"])
            annex.update({"categories": _annex_kinds(title), "sections": [], "forms": [],
                          "form_groups": [], "tables": [], "field_candidates": [], "conditions": [],
                          "notes": [], "technical_measurements": [], "catalog_items": []})
            current = annex
            assign(block, current)
            continue
        if annex:
            assign(block, annex)
            continue
        if closing:
            assign(block, closing)
            continue
        is_closing_paragraph = bool(text and PROMULGATION.match(text))
        is_signature_table = False
        if article and block["type"] == "table":
            table_text = " ".join(p["text"] for p in iter_paragraphs(block))
            if SIGNATURE.search(table_text):
                remaining = body[index + 1:]
                # A table containing a minister's name inside an article is
                # not necessarily the document's closing signature.
                upcoming = []
                for later in remaining:
                    later_text = displayed_text(later).strip() if later["type"] == "paragraph" else ""
                    if ANNEX.match(later_text):
                        break
                    if ARTICLE.match(later_text):
                        upcoming.append(later_text)
                        break
                is_signature_table = not upcoming
        if article and (is_closing_paragraph or is_signature_table):
            closing = add("closing", "closing", root["id"], heading_block=block["id"])
            current = closing
            assign(block, current)
            continue
        if quotation_balance or (article and QUOTED_PROVISION.match(text)):
            # A quoted amendment is part of the current unit. Its numbered
            # provisions belong to the amended document, not this document.
            block["quoted_amendment"] = True
            quotation_balance += text.count("“") - text.count("”")
            quotation_balance = max(0, quotation_balance)
            assign(block, current)
            continue
        if match := HEADER.match(text):
            name, num, title = match.groups()
            name = re.sub(r"\s+", " ", name.lower())
            kind = {"phần": "part", "chương": "chapter", "mục": "section", "tiểu mục": "subsection"}[name]
            if kind == "part":
                parent, chapter, section, subsection = root, None, None, None
            elif kind == "chapter":
                parent, section, subsection = part or root, None, None
            elif kind == "section":
                parent, subsection = chapter or part or root, None
            else:
                parent = section or chapter or part or root
            node = add(f"{parent['id']}/{kind}:{num.upper()}", kind, parent["id"], num.upper(), title or "", block["id"])
            if kind == "part": part = node
            elif kind == "chapter": chapter = node
            elif kind == "section": section = node
            else: subsection = node
            article = clause = point = None
            current = node
            pending_title = node if not title else None
            title_continues = bool(title)
            assign(block, current)
            continue
        if match := ARTICLE.match(text):
            num, title = match.groups()
            parent = subsection or section or chapter or part or root
            article = add(f"article:{num.lower()}", "article", parent["id"], num.lower(), title.strip(), block["id"])
            clause = point = None
            current = article
            pending_title = None
            title_continues = False
            assign(block, current)
            continue
        if pending_title:
            pending_title["title"] = text
            pending_title = None
            title_continues = True
            assign(block, current)
            continue
        if title_continues and _continues_heading(current["title"], text):
            # Upper-case headings wrap over several paragraphs, e.g.
            # "NGƯỜI ĐIỀU KHIỂN PHƯƠNG TIỆN THAM GIA" / "GIAO THÔNG ĐƯỜNG BỘ".
            current["title"] = f"{current['title']} {text}"
            assign(block, current)
            continue
        title_continues = False
        if article and (match := CLAUSE.match(text)):
            num = match.group(1).lower()
            clause = add(f"{article['id']}/clause:{num}", "clause", article["id"], num, "", block["id"])
            point = None
            current = clause
        elif article and (match := POINT.match(text)):
            num = match.group(1).lower()
            parent = clause or article
            point = add(f"{parent['id']}/point:{num}", "point", parent["id"], num, "", block["id"])
            if not clause:
                warnings.append({"code": "point_without_clause", "block_id": block["id"]})
            current = point
        assign(block, current)

    # Derivations below are intentionally references to source blocks, not
    # assertions that a row, form field or condition has been interpreted.
    by_id = {block["id"]: block for block in body}
    for node in nodes:
        if node["kind"] != "annex":
            continue
        last_paragraph = None
        active_form = None
        for block_id in node["block_ids"]:
            block = by_id[block_id]
            if block["type"] == "table":
                header = [c["id"] for c in block["rows"][0]["cells"]] if block["rows"] else []
                categories = node["categories"]
                role = next((kind for kind in ("classification", "technical_specification", "catalog", "form")
                             if kind in categories), "undetermined")
                node["tables"].append({"block_id": block_id, "preceding_paragraph_id": last_paragraph,
                                       "rows": len(block["rows"]), "role_candidate": role,
                                       "header_cell_candidates": header})
            for para in iter_paragraphs(block):
                text = displayed_text(para).strip()
                if not text:
                    continue
                if block["type"] == "paragraph":
                    last_paragraph = para["id"]
                if FORM.match(text):
                    node["forms"].append({"block_id": para["id"], "text": text})
                    if (block["type"] == "table" and active_form
                            and block_id not in active_form["block_ids"]):
                        active_form["block_ids"].append(block_id)
                    active_form = {"heading_block_id": para["id"], "title": text, "block_ids": [block_id]}
                    node["form_groups"].append(active_form)
                if ANNEX_HEADING.match(text) and block["type"] == "paragraph":
                    node["sections"].append({"block_id": para["id"], "text": text})
                    if "catalog" in node["categories"] or "classification" in node["categories"]:
                        node["catalog_items"].append({"block_id": para["id"], "text": text})
                if PLACEHOLDER.search(text) or re.match(r"^\s*(?:Kính\s+gửi|Họ\s+và\s+tên|Địa\s+chỉ)\s*:", text, re.I):
                    node["field_candidates"].append({"block_id": para["id"], "text": text})
                if CONDITION.search(text):
                    node["conditions"].append({"block_id": para["id"], "text": text})
                if NOTE.match(text):
                    node["notes"].append({"block_id": para["id"], "text": text})
                if "technical_specification" in node["categories"]:
                    # Evidence is sliced from raw paragraph text, never from
                    # the synthetic automatic-numbering label.
                    for found in MEASUREMENT.finditer(para["text"]):
                        node["technical_measurements"].append({"block_id": para["id"],
                            "span": {"start": found.start(), "end": found.end()}, "text": found.group()})
            if active_form and block_id not in active_form["block_ids"]:
                active_form["block_ids"].append(block_id)
        if "form" in node["categories"] and not node["form_groups"]:
            node["form_groups"].append({"heading_block_id": node["heading_block_id"],
                                        "title": node["title"], "block_ids": list(node["block_ids"])})

    return {"nodes": nodes, "block_owners": owners, "warnings": warnings}
