"""Recognise explicit legal citations and link only to existing same-file units."""
from __future__ import annotations

import re
from .docx_reader import iter_paragraphs

SEP = r"(?:\s*,\s*|\s+(?:và|hoặc|đến)\s+)"
POINT_VALUE = r"[a-zđ]\d*(?![\w])"
NUM_VALUE = r"(?:\d+[a-z]?|này)(?![\w])"
ANNEX_VALUE = r"(?:[ivxlcdm]+|\d+[a-z]?)(?![\w])"
POINTS = rf"(?:các\s+)?điểm\s+{POINT_VALUE}(?:{SEP}(?:điểm\s+)?{POINT_VALUE})*"
CLAUSES = rf"(?:các\s+)?khoản\s+{NUM_VALUE}(?:{SEP}(?:khoản\s+)?{NUM_VALUE})*"
ARTICLES = rf"(?:các\s+)?điều\s+{NUM_VALUE}(?:{SEP}(?:điều\s+)?{NUM_VALUE})*"
ANNEXES = rf"(?:các\s+)?phụ\s+lục\s+(?:số\s+)?{ANNEX_VALUE}(?:{SEP}(?:phụ\s+lục\s+)?{ANNEX_VALUE})*"
# A gloss in parentheses that names no legal unit, e.g. "điểm b, điểm c
# (trong trường hợp người vi phạm là người dưới 16 tuổi) khoản 4 Điều 9".
# It qualifies the citation but does not end it.
# "người điều khiển" is an ordinary word; "điểm a", "khoản 2", "Điều này" are units.
UNIT_MENTION = r"(?<!\w)(?:điều|khoản|điểm|phụ\s+lục)\s+(?:số\s+)?(?:\d|này(?!\w)|[a-zđ]\d*(?!\w)|[ivxlcdm]+(?!\w))"
GLOSS = rf"\((?:(?!{UNIT_MENTION})[^()])*\)"
OPT_GLOSS = rf"(?:\s*{GLOSS})?"
# Citations of larger units are capitalised ("Chương II", "Mục 1 Chương III",
# "Chương này"); matching case-sensitively keeps out "CHƯƠNG I" headings of
# training programmes and "mục 4 của Biên bản" inside forms.
CHAPTER = r"(?-i:Chương)\s+(?:(?-i:[IVXLCDM]+)|\d+[A-Za-z]?|này)(?!\w)"
SECTION = r"(?-i:Mục)\s+(?:\d+[A-Za-z]?|này)(?!\w)"
PART = r"(?-i:Phần)\s+(?:thứ\s+\w+|(?-i:[IVXLCDM]+)(?!\w)|\d+(?!\w)|này(?!\w))"
REF = re.compile(
    rf"(?<!\w)(?:(?P<points>{POINTS})(?:{OPT_GLOSS}\s*,?\s+(?:của\s+)?(?P<point_clauses>{CLAUSES}))?"
    rf"(?:{OPT_GLOSS}\s+(?:của\s+)?(?P<point_articles>{ARTICLES}))?"
    rf"|(?P<clauses>{CLAUSES})(?:{OPT_GLOSS}\s+(?:của\s+)?(?P<clause_articles>{ARTICLES}))?"
    rf"|(?P<articles>{ARTICLES})|(?P<annexes>{ANNEXES})"
    rf"|(?P<sections>{SECTION})(?:\s+(?:của\s+)?(?P<section_chapters>{CHAPTER}))?(?:\s+(?:của\s+)?(?P<section_parts>{PART}))?"
    rf"|(?P<chapters>{CHAPTER})(?:\s+(?:của\s+)?(?P<chapter_parts>{PART}))?)", re.I)
GLOSS_RE = re.compile(GLOSS, re.I)
# "khoản trên" points back to a unit; "điểm trên Trang thông tin…" and "các
# điểm trên lộ trình" use "trên" as a preposition ("on"), so a noun follows.
DEICTIC = re.compile(
    r"(?<!\w)(?:điểm|khoản|điều)\s+(?:nêu\s+trên|đó|trên(?=\s*(?:$|[,.;:)”\"])|\s+(?:của|này|thì|và|hoặc|"
    r"được|phải|không|nếu|khi|đối|là|có|đã|sẽ|cũng|mà|bị)(?!\w)))(?!\w)", re.I)
LIST_SEMICOLON = re.compile(r"\s*;\s*")
LIST_COMMA = re.compile(r"\s*(?:,|,?\s*(?:và|hoặc))\s*", re.I)
# An amending article names what it amends: "Sửa đổi, bổ sung một số điều của
# Luật ...". A procedure such as "Thủ tục bổ sung xe tập lái" is not one.
AMENDMENT_TITLE = re.compile(
    r"^\s*(?:sửa\s+đổi|bổ\s+sung|bãi\s+bỏ|thay\s+thế)\b.*\b(?:bộ\s+luật|luật|nghị\s+định|thông\s+tư|"
    r"nghị\s+quyết|pháp\s+lệnh|quyết\s+định|văn\s+bản)\b", re.I | re.S)
EXTERNAL = re.compile(r"^\s*(?:của\s+|theo\s+)?(?P<kind>Bộ\s+luật|Luật|Nghị\s+định|Thông\s+tư|Nghị\s+quyết|Quyết\s+định|Pháp\s+lệnh)\b(?P<tail>[^.;\n]{0,90})", re.I)


def values(text: str, pattern: str) -> list[str]:
    clean = re.sub(r"\b(?:các|điểm|khoản|điều|phụ|lục|số|và|hoặc|đến)\b", " ", text, flags=re.I)
    return [x.lower() for x in re.findall(pattern, clean, re.I)]


def extract_references(document: dict, structure: dict) -> list[dict]:
    nodes = structure["nodes"]
    by_id = {x["id"]: x for x in nodes}
    owner = structure["block_owners"]
    paragraphs = {p["id"]: p for block in document["blocks"] for p in iter_paragraphs(block)}
    refs: list[dict] = []

    def ancestor(node: dict | None, kind: str) -> dict | None:
        while node:
            if node["kind"] == kind:
                return node
            node = by_id.get(node["parent_id"])
        return None

    def children(kind: str, number: str, parent: str | None = None) -> list[dict]:
        return [x for x in nodes if x["kind"] == kind and x["number"] == number
                and (parent is None or x["parent_id"] == parent)]

    def inherited_external(node: dict | None) -> bool:
        article = ancestor(node, "article")
        if not article:
            return False
        if AMENDMENT_TITLE.match(article["title"]):
            return True
        clause = ancestor(node, "clause")
        if clause:
            for block_id in clause["block_ids"]:
                para = paragraphs.get(block_id)
                if para and re.search(r"(?:sửa\s+đổi|bổ\s+sung|bãi\s+bỏ).{0,250}(?:Luật|Nghị\s+định|các\s+văn\s+bản)",
                                      para["text"], re.I | re.S):
                    return True
        for block_id in article["block_ids"]:
            para = paragraphs.get(block_id)
            if para and re.search(r"quy\s+định\s+chi\s+tiết.{0,180}\b(?:Luật|Bộ\s+luật|Nghị\s+định)\b(?!\s+này)", para["text"], re.I | re.S):
                return True
        return False

    def expand_range(numbers: list[str], group: str, kind: str, parent: str) -> list[str] | None:
        if not re.search(r"\bđến\b", group, re.I):
            return numbers
        if len(numbers) != 2:
            return None
        siblings = [n for n in nodes if n["kind"] == kind and n["parent_id"] == parent]
        sequence = [n["number"] for n in siblings]
        if len(set(sequence)) != len(sequence) or any(n not in sequence for n in numbers):
            return None
        first, last = sequence.index(numbers[0]), sequence.index(numbers[1])
        return sequence[first:last + 1] if first <= last and last - first < 50 else None

    def candidates_for(kind: str, node: dict | None) -> list[str]:
        article = ancestor(node, "article")
        if not article:
            return []
        result = []
        for item in nodes:
            if item["kind"] == kind and ancestor(item, "article") == article:
                result.append(item["id"])
        return result[:12] if len(result) <= 12 else []

    def make_reference(para: dict, match: re.Match, deictic: bool = False,
                       trailing_article: tuple[str, int, int, bool] | None = None):
        text = para["text"]
        node = by_id.get(owner.get(para["id"], ""))
        current_article = ancestor(node, "article")
        current_clause = ancestor(node, "clause")
        current_annex = ancestor(node, "annex")
        quote = match.group(0)
        ref = {"id": f"ref:{len(refs) + 1:06d}", "source_node_id": node["id"] if node else None,
               "source_block_id": para["id"], "span": {"start": match.start(), "end": match.end()},
               "text": quote, "scope": "unknown", "status": "unresolved", "method": "rule",
               "target_ids": [], "candidate_ids": [], "reason": ""}
        if deictic:
            kind = "point" if quote.lower().startswith("điểm") else "clause" if quote.lower().startswith("khoản") else "article"
            ref.update({"status": "ambiguous", "reason": "deictic_reference_requires_context",
                        "candidate_ids": candidates_for(kind, node)})
            refs.append(ref)
            return

        after = text[match.end():]
        groups = match.groupdict()
        point_text = groups.get("points")
        clause_text = groups.get("point_clauses") or groups.get("clauses")
        article_text = groups.get("point_articles") or groups.get("clause_articles") or groups.get("articles")
        annex_text = groups.get("annexes")
        chapter_text = groups.get("chapters") or groups.get("section_chapters")
        section_text = groups.get("sections")
        part_text = groups.get("chapter_parts") or groups.get("section_parts")
        larger_unit = bool(chapter_text or section_text)
        if not article_text and trailing_article and not annex_text and not larger_unit:
            article_text = trailing_article[0]
            ref["article_context"] = {"text": article_text,
                                      "span": {"start": trailing_article[1], "end": trailing_article[2]}}
            if trailing_article[3]:
                ref.update({"scope": "external", "status": "external",
                            "reason": "coordinated_list_refers_to_another_document"})
                refs.append(ref)
                return
        same = bool(re.search(r"\b(?:điều|khoản|chương|mục|phần)\s+này\b", quote, re.I) or
                    (article_text and re.search(r"\bđiều\s+này\b", article_text, re.I)) or
                    re.match(r"\s*(?:của\s+)?(?:Luật|Nghị\s+định|Thông\s+tư|Nghị\s+quyết)\s+này\b", after, re.I))
        if para.get("quoted_amendment"):
            ref.update({"scope": "external_context", "status": "ambiguous",
                        "reason": "quoted_amendment_uses_amended_document_scope"})
            refs.append(ref)
            return
        if current_article and AMENDMENT_TITLE.match(current_article["title"]):
            ref.update({"scope": "external_context", "status": "ambiguous",
                        "reason": "amendment_provision_scope_requires_review"})
            refs.append(ref)
            return
        external = EXTERNAL.match(after)
        if external and not same and not re.match(r"\s+này\b", external.group("tail"), re.I):
            # "quyết định đặt biển báo" is a verb phrase, not a document.
            kind = re.sub(r"\s+", " ", external.group("kind").lower())
            if kind != "quyết định" or re.match(r"\s+(?:số\s+)?\d", external.group("tail"), re.I):
                ref.update({"scope": "external", "status": "external", "reason": "explicit_other_document"})
                refs.append(ref)
                return
        if not same and inherited_external(node):
            ref.update({"scope": "external_context", "status": "ambiguous",
                        "reason": "introductory_provision_refers_to_another_document"})
            refs.append(ref)
            return
        if current_annex and not same and not annex_text:
            ref.update({"status": "ambiguous", "reason": "annex_scope_not_explicit"})
            refs.append(ref)
            return

        targets: list[str] = []
        errors: list[str] = []
        def choose(kind: str, number: str, parent: str | None = None) -> dict | None:
            matches = children(kind, number, parent)
            if len(matches) == 1:
                return matches[0]
            errors.append(f"{kind}:{number}:{'missing' if not matches else 'duplicate'}")
            ref["candidate_ids"].extend(x["id"] for x in matches)
            return None

        def label(unit_text: str) -> str:
            return re.sub(r"^\S+\s+", "", unit_text.strip())

        if larger_unit:
            # "Chương II", "Chương này", "Mục 1 Chương III", "Mục 2" (of the
            # current chapter), optionally qualified by "Phần ...".
            part = chapter = None
            scope_ok = True
            if part_text:
                part_label = label(part_text)
                if part_label.lower() == "này":
                    part = ancestor(node, "part")
                    if not part:
                        errors.append("current_part_missing")
                elif part_label.lower().startswith("thứ"):
                    errors.append("part_ordinal_label_unsupported")
                else:
                    part = choose("part", part_label.upper())
                scope_ok = part is not None
            if chapter_text and scope_ok:
                chapter_label = label(chapter_text)
                if chapter_label.lower() == "này":
                    chapter = ancestor(node, "chapter")
                    if not chapter:
                        errors.append("current_chapter_missing")
                else:
                    chapter = choose("chapter", chapter_label.upper(), part["id"] if part else None)
                scope_ok = chapter is not None
            if section_text and scope_ok:
                section_label = label(section_text)
                if section_label.lower() == "này":
                    section = ancestor(node, "section")
                    if not section:
                        errors.append("current_section_missing")
                else:
                    parent = chapter or (None if chapter_text else ancestor(node, "chapter"))
                    section = choose("section", section_label.upper(), parent["id"]) if parent else None
                    if not parent:
                        errors.append("section_scope_missing")
                if section:
                    targets.append(section["id"])
            elif chapter and not section_text:
                targets.append(chapter["id"])
        elif annex_text:
            annex_numbers = values(annex_text, r"(?<!\w)(?:[ivxlcdm]+|\d+[a-z]?)(?!\w)")
            annex_numbers = [x.upper() for x in annex_numbers]
            if "đến" in annex_text.lower():
                expanded = expand_range(annex_numbers, annex_text, "annex", "document")
                if expanded is None:
                    errors.append("annex_range_ambiguous")
                else:
                    annex_numbers = expanded
            for number in annex_numbers:
                target = choose("annex", number, "document")
                if target:
                    targets.append(target["id"])
        else:
            article_numbers = values(article_text, r"(?<!\w)(?:\d+[a-z]?|này)(?!\w)") if article_text else []
            selected_articles = []
            if article_numbers:
                if len(article_numbers) > 1 and (point_text or clause_text):
                    # Each repeated "Điều" identifies a separate target. The
                    # subdivision preceding it belongs to the first article.
                    # Without repetitions ("khoản 1 các Điều 5 và 6") the
                    # grammar is ambiguous, so do not guess the binding.
                    if len(re.findall(r"\bđiều\b", article_text, re.I)) != len(article_numbers):
                        errors.append("multiple_articles_with_subdivisions")
                elif len(article_numbers) > 1 and "đến" in article_text.lower():
                    # Articles can be in different chapters, so preserve node order.
                    sequence = [x["number"] for x in nodes if x["kind"] == "article"]
                    if len(article_numbers) == 2 and all(x in sequence for x in article_numbers):
                        first, last = map(sequence.index, article_numbers)
                        if first <= last and last - first < 50:
                            article_numbers = sequence[first:last + 1]
                        else:
                            errors.append("article_range_ambiguous")
                    else:
                        errors.append("article_range_ambiguous")
                for number in article_numbers:
                    target = current_article if number == "này" else choose("article", number)
                    if target:
                        selected_articles.append(target)
                    elif number == "này":
                        errors.append("current_article_missing")
            elif current_article:
                selected_articles = [current_article]
            else:
                errors.append("article_scope_missing")

            for article_index, selected_article in enumerate(selected_articles):
                if "multiple_articles_with_subdivisions" in errors:
                    ref["candidate_ids"].extend(x["id"] for x in selected_articles)
                    continue
                if article_index > 0 and (clause_text or point_text):
                    targets.append(selected_article["id"])
                    continue
                if not clause_text and not point_text:
                    targets.append(selected_article["id"])
                    continue
                clause_numbers = values(clause_text, r"(?<!\w)(?:\d+[a-z]?|này)(?!\w)") if clause_text else []
                if len(clause_numbers) > 1 and clause_text and "đến" in clause_text.lower():
                    expanded = expand_range(clause_numbers, clause_text, "clause", selected_article["id"])
                    if expanded is None:
                        errors.append("clause_range_ambiguous")
                    else:
                        clause_numbers = expanded
                if not clause_numbers and current_clause and selected_article == current_article:
                    clause_numbers = [current_clause["number"]]
                if not clause_numbers:
                    errors.append("clause_scope_missing")
                    continue
                for idx, number in enumerate(clause_numbers):
                    target_clause = current_clause if number == "này" and selected_article == current_article else choose("clause", number, selected_article["id"])
                    if not target_clause:
                        continue
                    # "điểm a khoản 1 và khoản 2" refers to point a of the
                    # first clause and to the second clause as a whole.
                    if point_text and idx == 0:
                        point_numbers = values(point_text, r"(?<!\w)[a-zđ]\d*(?!\w)")
                        if "đến" in point_text.lower():
                            expanded = expand_range(point_numbers, point_text, "point", target_clause["id"])
                            if expanded is None:
                                errors.append("point_range_ambiguous")
                            else:
                                point_numbers = expanded
                        for pnum in point_numbers:
                            target_point = choose("point", pnum, target_clause["id"])
                            if target_point:
                                targets.append(target_point["id"])
                    else:
                        targets.append(target_clause["id"])
        ref["target_ids"] = list(dict.fromkeys(targets))
        ref["candidate_ids"] = list(dict.fromkeys(ref["candidate_ids"]))
        ref["scope"] = "internal_explicit" if same else "internal_inferred"
        if errors:
            ref["status"] = ("partially_resolved" if targets else
                             "ambiguous" if any(":duplicate" in error for error in errors) else "unresolved")
            ref["reason"] = ";".join(errors)
        else:
            ref["status"] = "resolved"
            ref["reason"] = "targets_exist_in_same_document"
        refs.append(ref)

    for para in paragraphs.values():
        text = para["text"]
        source_node = by_id.get(owner.get(para["id"], ""))
        seen_spans = []
        matches = list(REF.finditer(text))
        trailing: dict[int, tuple[str, int, int, bool]] = {}
        next_article = None
        # The article closing a list applies to the subdivisions before it.
        # ";" separates list items, as does "," / "và" / "hoặc" when the
        # article itself follows a subdivision ("điểm b khoản 5, điểm c khoản
        # 9 Điều 7"). "khoản 1 và Điều 5" stays unbound: a bare article there
        # may be a separate target rather than the shared article.
        next_has_subdivision = False
        for i in range(len(matches) - 1, -1, -1):
            match = matches[i]
            if i + 1 < len(matches):
                # "Khoản 10 (trong trường hợp …); điểm a khoản 14 Điều 12":
                # a gloss between items does not end the list.
                gap = GLOSS_RE.sub("", text[match.end():matches[i + 1].start()])
                if not (LIST_SEMICOLON.fullmatch(gap)
                        or (next_has_subdivision and LIST_COMMA.fullmatch(gap))):
                    next_article = None
            group = next((name for name in ("point_articles", "clause_articles", "articles") if match.group(name)), None)
            if group:
                marker = EXTERNAL.match(text[match.end():])
                other = bool(marker and not re.match(r"\s+này\b", marker.group("tail"), re.I)
                             and not re.search(r"\bđiều\s+này\b", match.group(group), re.I))
                next_article = (match.group(group), match.start(group), match.end(group), other)
                next_has_subdivision = group != "articles"
            elif match.group("chapters") or match.group("sections"):
                next_article = None  # an article cannot qualify a chapter or section
            elif next_article and not match.group("annexes"):
                trailing[i] = next_article
        # Another frequent form is "Điều 13 (điểm a khoản 4; điểm b khoản 5)".
        # Subdivisions inside that pair of parentheses belong to the article
        # immediately before it, not the source article.
        stack: list[int] = []
        article_before_paren = re.compile(r"(?i)(điều\s+(?:\d+[a-z]?|này))\s*$")
        for position, char in enumerate(text):
            if char == "(":
                stack.append(position)
            elif char == ")" and stack:
                opening = stack.pop()
                prior = article_before_paren.search(text[:opening])
                if prior:
                    context = (prior.group(1), prior.start(1), prior.end(1), False)
                    for i, item in enumerate(matches):
                        if opening < item.start() and item.end() <= position:
                            if not (item.group("point_articles") or item.group("clause_articles")
                                    or item.group("articles") or item.group("annexes")
                                    or item.group("chapters") or item.group("sections")):
                                trailing.setdefault(i, context)
        for i, match in enumerate(matches):
            if (source_node and para["id"] == source_node["heading_block_id"] and
                    source_node["kind"] in ("article", "annex", "part", "chapter", "section", "subsection")
                    and not text[:match.start()].strip()):
                continue
            make_reference(para, match, trailing_article=trailing.get(i))
            seen_spans.append((match.start(), match.end()))
        for match in DEICTIC.finditer(text):
            if not any(a <= match.start() < b for a, b in seen_spans):
                make_reference(para, match, deictic=True)
    return refs
