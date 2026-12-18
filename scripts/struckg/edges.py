"""Phân loại cạnh dẫn chiếu và chỉ mục dẫn chiếu ngược (đọc ngược ``references`` đã trích xuất).

Mỗi dẫn chiếu nội bộ đã phân giải ``nguồn -> đích`` được gán một nhãn theo vai trò của
quy định nguồn, bằng luật trên ba tín hiệu: tiêu đề điều nguồn, câu dẫn của khoản nguồn
và văn bản ngay trước dẫn chiếu (theo ``span``). Luật xét theo thứ tự, khớp trước thì dừng:

=============  ==============================================================  ==============
Nhãn           Điều kiện                                                       Mở rộng ngược
=============  ==============================================================  ==============
competence     tiêu đề "thẩm quyền xử phạt/lập biên bản" hoặc câu dẫn chức danh  khi câu hỏi hỏi thẩm quyền
               "… thẩm quyền xử phạt"
consequence    khoản/điểm nguồn có "… thì buộc …"/"Buộc …" (khắc phục hậu quả)  có
procedure      tiêu đề "Thủ tục xử phạt"/"nguyên tắc xử phạt"                  không
exception      mọi văn bản: "trừ…"/"ngoại trừ"/"không thuộc"/"không áp dụng     không
               đối với" cùng mệnh đề, ngay trước dẫn chiếu
preventive     tiêu đề "Tạm giữ…" hoặc câu dẫn "Để ngăn chặn ngay…"            có
consequence    câu dẫn "Ngoài việc bị…"/"Tịch thu…"/"Tước quyền…"              có
exception      khoản phạt tiền, có "trừ" đứng trước dẫn chiếu trong block      không
aggravation    khoản phạt tiền, block có "gây tai nạn"/"tái phạm"              có (+ bước 2)
owner          khoản phạt tiền, "Giao phương tiện hoặc để cho…"                khi câu hỏi nói về chủ xe
other          còn lại                                                         có
=============  ==============================================================  ==============

Chỉ giữ cạnh có nguồn trong một điều và đích là khoản/điểm: phụ lục, chương, mục không
thuộc corpus truy hồi. Không dùng nhãn câu hỏi; luật chỉ dựa trên văn phong chung của văn
bản xử phạt. Phiên bản 2 (2026-12-08) thu hẹp competence/procedure về thẩm quyền/thủ tục
*xử phạt* và nhận thêm khoản "Tịch thu…/Tước quyền…" là hệ quả, sau khi đọc mẫu kiểm chứng.
Phiên bản 3 (2026-12-09), sửa sau khi đọc mẫu kiểm chứng 2 (độ đúng độc lập của v2: 0.925):
exception theo nghĩa chung "quy định nguồn loại trừ việc áp dụng chính nó cho trường hợp ở
đích" cho mọi văn bản; khoản/điểm "… thì buộc …" là hệ quả kể cả trong điều thủ tục.
Phiên bản 4 (2026-12-18), sửa lỗi thứ tự luật tìm thấy khi đọc lại mã: loại trừ ngay trước dẫn chiếu được
xét trước câu dẫn hình thức bổ sung và điều tạm giữ (đổi nhãn 3 cạnh NĐ 168 thành exception).
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

from ..legal_extractor.docx_reader import iter_paragraphs

LABELS = ("competence", "procedure", "preventive", "consequence", "exception", "aggravation", "owner", "other")

# Chỉ thẩm quyền/thủ tục *xử phạt*: "thẩm quyền cấp giấy phép", "Thủ tục cấp…" là quy định hành chính thường.
COMPETENCE_TITLE = re.compile(r"[Tt]hẩm quyền (xử phạt|lập biên bản)")
COMPETENCE_LEAD = re.compile(r"^\d+\.\s*(Trưởng|Chủ tịch|Cảnh sát|Thanh tra|Giám đốc|Cục trưởng|Người có thẩm quyền"
                             r"|Chiến sĩ|Trạm trưởng|Đội trưởng).*thẩm quyền xử phạt")
PROCEDURE_TITLE = re.compile(r"(Thủ tục|[Nn]guyên tắc) xử phạt")
PREVENTIVE_TITLE = re.compile(r"^Tạm giữ|tạm giữ phương tiện", re.I)
PREVENTIVE_LEAD = re.compile(r"^\d+\.\s*Để ngăn chặn")
# Khoản hình thức xử phạt bổ sung: "Ngoài việc bị…", hoặc mở đầu thẳng bằng "Tịch thu…"/"Tước quyền…".
CONSEQUENCE_LEAD = re.compile(r"^\d+\.\s*(Ngoài việc bị|Tịch thu|Tước quyền)")
FINE_LEAD = re.compile(r"^\d+\.\s*(Phạt tiền|Phạt cảnh cáo)")
EXCEPT = re.compile(r"\btrừ\b")
# Loại trừ phạm vi áp dụng, mọi văn bản: dấu hiệu ở cùng mệnh đề, ngay trước dẫn chiếu.
# "trừ điểm giấy phép lái xe"/"trừ 06 điểm" là khấu trừ điểm, không phải loại trừ.
SCOPE_EXCEPT = re.compile(r"(\b(ngoại )?trừ\b(?!\s+(\d+\s+)?điểm\s+(giấy phép|GPLX))|không thuộc"
                          r"|không áp dụng (đối với|cho))[^.;:]{0,80}$")
# Biện pháp khắc phục gắn với hành vi ở đích: "Thực hiện hành vi … quy định tại … thì buộc …".
REMEDY = re.compile(r"\bthì (bị )?buộc\b|^(\d+\.|[a-zđ]\))\s*Buộc")
AGGRAVATION = re.compile(r"gây tai nạn|tái phạm")
OWNER = re.compile(r"Giao phương tiện hoặc để cho|giao xe hoặc để cho|để cho người", re.I)

# Điều kiện theo câu hỏi cho hai nhãn chỉ cần khi câu hỏi nhắc tới.
COMPETENCE_QUERY = re.compile(r"thẩm quyền|ai (có quyền )?xử phạt|cấp nào|Trưởng Công an|Chủ tịch", re.I)
# Ứng viên ``wide_competence`` (scenario_v5/preregistration.md, Sửa đổi 1): thêm chức danh và "có (được) quyền".
COMPETENCE_QUERY_WIDE = re.compile(
    COMPETENCE_QUERY.pattern + r"|Đội trưởng|Trưởng phòng|Trưởng trạm|Trạm trưởng|Chánh thanh tra|Thanh tra viên"
    r"|Cục trưởng|Giám đốc Công an|Trưởng đoàn|có (được )?quyền", re.I)
OWNER_QUERY = re.compile(r"chủ xe|chủ phương tiện|giao xe|cho mượn|để cho người|giao phương tiện", re.I)
NOT_OWNER_QUERY = re.compile(r"không phải (là )?chủ", re.I)
TARGET_KINDS = frozenset({"clause", "point"})
ALWAYS = frozenset({"consequence", "preventive", "aggravation", "other"})
SECOND_HOP = frozenset({"consequence", "preventive"})


def within(node_id: str, ancestor: str) -> bool:
    return node_id == ancestor or node_id.startswith(ancestor + "/")


def allowed(label: str, query: str, policy: str = "filtered", competence: str = "base") -> bool:
    """Whether a reverse edge with ``label`` is followed for ``query``.

    ``policy``: ``filtered`` (mặc định), ``filtered_no_other`` (như ``filtered`` nhưng không đi nhãn ``other``)
    hoặc ``all``. ``competence``: ``base`` hoặc ``wide`` (mẫu nhận diện câu hỏi thẩm quyền).
    """
    if policy == "all":
        return True
    if policy not in ("filtered", "filtered_no_other"):
        raise ValueError(f"Chính sách cạnh không hợp lệ: {policy}")
    if label == "other" and policy == "filtered_no_other":
        return False
    if label in ALWAYS:
        return True
    if label == "competence":
        pattern = {"base": COMPETENCE_QUERY, "wide": COMPETENCE_QUERY_WIDE}[competence]
        return bool(pattern.search(query))
    if label == "owner":
        return bool(OWNER_QUERY.search(query)) and not NOT_OWNER_QUERY.search(query)
    return False


class DocumentEdges:
    """Labelled reference edges of one extracted document."""

    def __init__(self, data: dict):
        self.filename = data["source"]["filename"]
        self.nodes = {n["id"]: n for n in data["structure"]["nodes"]}
        self.text = {p["id"]: p["text"] for b in data["blocks"] for p in iter_paragraphs(b)}
        self.edges: list[dict] = []
        self.skipped = 0  # cạnh có nguồn/đích ngoài các điều (phụ lục, chương, mục)
        for ref in data["references"]:
            if ref["status"] != "resolved" or ref["scope"] not in ("internal_explicit", "internal_inferred"):
                continue
            source = ref.get("source_node_id")
            if source not in self.nodes:
                continue
            if not source.startswith("article:"):
                # Nguồn nằm trong phụ lục: phụ lục không thuộc corpus truy hồi.
                self.skipped += len(ref.get("target_ids") or [])
                continue
            label = self.classify(ref)
            for target in ref.get("target_ids") or []:
                # Chỉ đích là khoản/điểm. Đích cấp điều ("Điều này") quá rộng: mọi đơn vị của điều
                # đều nhận nó. Phụ lục, chương, mục không thuộc corpus truy hồi (chỉ gồm các điều).
                if target not in self.nodes or self.nodes[target]["kind"] not in TARGET_KINDS:
                    self.skipped += 1
                    continue
                if not within(source, target) and not within(target, source):
                    self.edges.append({"source": source, "target": target, "label": label,
                                       "reference_id": ref["id"], "reference_text": ref["text"]})
        self.incoming: dict[str, list[dict]] = defaultdict(list)
        for edge in self.edges:
            self.incoming[edge["target"]].append(edge)
        self._reverse: dict[str, list[tuple[str, str]]] = {}

    def _lead(self, node_id: str) -> str:
        node = self.nodes[node_id]
        clause = self.nodes.get(node.get("parent_id"), node) if node["kind"] == "point" else node
        return " ".join(self.text.get(b, "") for b in clause.get("block_ids", []))

    def classify(self, ref: dict) -> str:
        source = ref["source_node_id"]
        title = self.nodes[source.split("/")[0]].get("title", "") or ""
        lead = self._lead(source)
        block = self.text.get(ref.get("source_block_id"), "")
        before = block[:ref["span"]["start"]] if ref.get("span") else block
        if COMPETENCE_TITLE.search(title) or COMPETENCE_LEAD.search(lead):
            return "competence"
        own = " ".join(self.text.get(b, "") for b in self.nodes[source].get("block_ids", []))
        if REMEDY.search(own) and not SCOPE_EXCEPT.search(before):
            return "consequence"
        if PROCEDURE_TITLE.search(title):
            return "procedure"
        # Loại trừ ngay trước dẫn chiếu thắng vai trò của khoản: "Ngoài việc bị… tịch thu…, trừ hành vi
        # quy định tại…" hay "(trừ trường hợp quy định tại…)" trong điều tạm giữ không áp dụng cho đích.
        if SCOPE_EXCEPT.search(before):
            return "exception"
        if PREVENTIVE_TITLE.search(title) or PREVENTIVE_LEAD.search(lead):
            return "preventive"
        if CONSEQUENCE_LEAD.search(lead):
            return "consequence"
        if FINE_LEAD.search(lead):
            if EXCEPT.search(before):
                return "exception"
            if AGGRAVATION.search(block):
                return "aggravation"
            if OWNER.search(block):
                return "owner"
        return "other"

    def reverse(self, unit: str) -> list[tuple[str, str]]:
        """(source, label) of provisions citing ``unit``, an ancestor below article level, or a descendant.

        A source with several labels keeps the first by rule order of ``LABELS``.
        """
        if unit not in self._reverse:
            found: dict[str, str] = {}
            for target, edges in self.incoming.items():
                if not (within(unit, target) or within(target, unit)):
                    continue
                for edge in edges:
                    source = edge["source"]
                    if within(source, unit) or within(unit, source):
                        continue
                    old = found.get(source)
                    if old is None or LABELS.index(edge["label"]) < LABELS.index(old):
                        found[source] = edge["label"]
            self._reverse[unit] = sorted(found.items())
        return self._reverse[unit]


def load_edges(extracted: Path) -> dict[str, DocumentEdges]:
    """Edges of every ``*/document.json`` under ``extracted``, keyed by source filename."""
    out = {}
    for path in sorted(Path(extracted).glob("*/document.json")):
        doc = DocumentEdges(json.loads(path.read_text(encoding="utf-8")))
        out[doc.filename] = doc
    return out
