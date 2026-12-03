"""Build a reproducible, source-grounded cross-reference retrieval set."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPECS = [
    ('luat_35_2024_qh15_v1', 'Luật 35/2024/QH15', 20),
    ('luat_36_2024_qh15_v1', 'Luật 36/2024/QH15', 24),
    ('nghi_dinh_151_2024_nd_cp', 'Nghị định 151/2024/NĐ-CP', 20),
    ('nghi_dinh_168_2024_nd_cp', 'Nghị định 168/2024/NĐ-CP', 27),
    ('nghi_dinh_94_2026_nd_cp', 'Nghị định 94/2026/NĐ-CP', 20),
    ('thong_tu_38_2024_tt_bgtvt', 'Thông tư 38/2024/TT-BGTVT', 5),
    ('thong_tu_65_2024_tt_bca', 'Thông tư 65/2024/TT-BCA', 4),
]

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def article(node_id):
    match = re.match(r'^article:[^/]+', node_id or '')
    return match.group() if match else None

def lower_first(text):
    # Only the first letter: keep proper nouns such as "Bộ Công an".
    return text[:1].lower() + text[1:]

def numbers_after(word, text):
    """Numbers/letters cited after 'khoản'/'điểm' (lists such as 'khoản 1, 2 và 3')."""
    found = set()
    unit = r'\d+[a-zđ]?' if word != 'điểm' else r'[a-zđ]\d*'
    for m in re.finditer(rf'{word}\s+((?:{unit})(?:\s*(?:,|và|hoặc)\s*(?:{word}\s+)?{unit})*)', text, re.I):
        found.update(re.findall(unit, m.group(1), re.I))
    return {x.lower() for x in found}

def check_label(ref_text, source_node_id, targets, shared_article=''):
    """Compare the cited numbers with the gold targets; ranges are left to a reviewer.

    shared_article is the extractor's article_context text, e.g. 'Điều 22' at the
    end of 'điểm b khoản 1, điểm a khoản 3 Điều 22'.
    """
    source_article = article(source_node_id).split(':')[1]
    if shared_article:
        ref_text = ref_text + ' ' + shared_article
    articles = set(re.findall(r'Điều\s+(\d+[a-zđ]?)', ref_text))
    if re.search(r'Điều này|khoản này|điểm này', ref_text) or 'Điều' not in ref_text:
        articles.add(source_article)
    clauses, points = numbers_after('khoản', ref_text), numbers_after('điểm', ref_text)
    if re.search(r'\bkhoản này\b', ref_text):
        clauses |= {p.split(':')[1] for p in source_node_id.split('/') if p.startswith('clause:')}
    problems = []
    for t in targets:
        parts = dict(p.split(':', 1) for p in t.split('/'))
        if parts.get('article') not in articles:
            problems.append(f'{t}: điều')
        if clauses and 'clause' in parts and parts['clause'] not in clauses:
            problems.append(f'{t}: khoản')
        if points and 'point' in parts and parts['point'] not in points:
            problems.append(f'{t}: điểm')
    if re.search(r'\b(từ|đến)\b', ref_text):
        problems.append('khoảng (từ … đến …) cần đối chiếu tay')
    return {'status': 'consistent' if not problems else 'needs_review', 'problems': problems}

def main():
    pointer = load(ROOT / 'data/retrieval_index/current.json')
    result = []
    for stem, name, count in SPECS:
        doc = load(ROOT / 'data/extracted' / stem / 'document.json')
        chunk_data = load(ROOT / 'data/strucchunks' / stem / 'chunks.json')
        nodes = {n['id']: n for n in doc['structure']['nodes']}
        blocks = {b['id']: b for b in doc['blocks']}
        chunks = chunk_data['chunks']

        def chunks_for_blocks(ids):
            ids = set(ids)
            return sorted({c['source_chunk_id'] for c in chunks
                if any(s.get('block_id') in ids for s in c.get('source_segments', []))})

        def evidence(node_id):
            n = nodes[node_id]
            block_ids = list(dict.fromkeys(b for child in nodes.values()
                if child['id'] == node_id or child['id'].startswith(node_id + '/')
                for b in child.get('block_ids', [])))
            return {'node_id': node_id, 'article_node_id': article(node_id),
                    'heading_block_id': n.get('heading_block_id'),
                    'block_ids': block_ids, 'source_chunk_ids': chunks_for_blocks(block_ids)}

        candidates = []
        for r in doc['references']:
            targets = r.get('target_ids', [])
            v = r.get('verification') or {}
            source = r.get('source_node_id', '')
            block = blocks.get(r.get('source_block_id'), {})
            text = (block.get('text') or '').strip()
            if (r.get('status') != 'resolved' or r.get('scope') not in ('internal_explicit', 'internal_inferred')
                or v.get('review_required') or v.get('outcome') in ('disputed', 'disputed_unmapped', 'disputed_not_reference', 'llm_not_internal')
                or not article(source) or not targets or any(t not in nodes or nodes[t]['kind'] not in ('clause', 'point') or not article(t) for t in targets)
                or source in targets or not text or len(text) > 500 or r['text'] not in text
                or 'phụ lục' in text.lower() or not chunks_for_blocks([r['source_block_id']])):
                continue
            target_evidence = [evidence(t) for t in targets]
            if any(not e['source_chunk_ids'] for e in target_evidence):
                continue
            candidates.append((r, text, target_evidence))

        # Spread examples over different source articles before using a second
        # example from an article. The order is deterministic, not random.
        grouped = {}
        for item in candidates:
            grouped.setdefault(article(item[0]['source_node_id']), []).append(item)
        selected = []
        while len(selected) < count and grouped:
            for key in list(grouped):
                selected.append(grouped[key].pop(0))
                if not grouped[key]:
                    del grouped[key]
                if len(selected) == count:
                    break
        if len(selected) != count:
            raise ValueError(f'{stem}: requested {count}, only {len(selected)} valid references')

        for r, quote, target_evidence in selected:
            source_chunks = chunks_for_blocks([r['source_block_id']])
            source_article = article(r['source_node_id'])
            title = nodes[source_article].get('title', '')
            target_chunks = sorted({c for e in target_evidence for c in e['source_chunk_ids']})
            source_number = nodes[source_article].get('number')
            result.append({
                'id': f'REF-{len(result)+1:03d}',
                'category': 'internal_cross_reference',
                'question': f'Trong {name}, ở quy định về {lower_first(title)}, cụm dẫn chiếu “{r["text"]}” trong đoạn sau chỉ những quy định nào và các quy định đó có nội dung gì? “{quote}”',
                # Same intent without the verbatim source paragraph (template, not a human paraphrase).
                'question_no_quote': f'Trong {name}, Điều {source_number} về {lower_first(title)} có dẫn chiếu “{r["text"]}”. Các quy định được dẫn chiếu đó có nội dung gì?',
                'gold_target_articles': sorted({(stem, e['article_node_id']) for e in target_evidence}),
                'gold_source_block_ids': [r['source_block_id']],
                'label_check': check_label(r['text'], r['source_node_id'], r['target_ids'],
                                           (r.get('article_context') or {}).get('text', '')),
                'document': {'id': stem, 'name': name, 'source_filename': doc['source']['filename']},
                'reference': {'id': r['id'], 'text': r['text'], 'scope': r['scope'],
                    'source_node_id': r['source_node_id'], 'source_block_id': r['source_block_id'],
                    'source_span': r['span'], 'source_chunk_ids': source_chunks,
                    'target_node_ids': r['target_ids']},
                'gold_evidence': target_evidence,
                'gold_article_ids': sorted({source_article, *(e['article_node_id'] for e in target_evidence)}),
                'gold_source_chunk_ids': source_chunks,
                'gold_target_chunk_ids': target_chunks,
                'source_target_chunk_overlap': bool(set(source_chunks) & set(target_chunks)),
                'label_status': 'auto_resolved_requires_human_review',
            })

    assert len(result) == 120
    assert len({x['question'] for x in result}) == 120
    output = {
        'schema_version': '2.0',
        'description': '120 câu kiểm thử truy xuất dẫn chiếu nội bộ, không bao gồm phụ lục. v2 thêm question_no_quote, nhãn theo điều (gold_target_articles), nhãn theo đoạn (gold_source_block_ids, gold_evidence[].block_ids) và label_check.',
        'generation': pointer['generation'],
        'generation_metadata_sha256': pointer['metadata_sha256'],
        'annotation_note': 'Nhãn được tạo từ kết quả phân giải tham chiếu của dự án; chưa được chuyên gia pháp lý xác nhận. Không suy ra hiệu lực hiện hành của văn bản.',
        'evaluation_note': 'Câu hỏi đã cung cấp nguyên văn đoạn nguồn, đánh giá chính là tìm đủ các đích được dẫn (gold_evidence); có thể báo cáo thêm độ phủ nguồn. Một block dài có thể nằm trong nhiều chunk: danh sách chunk là ứng viên chứa block, không phải tất cả đều bắt buộc. Xem source_target_chunk_overlap để tách các ca cùng chunk.',
        'questions': result,
    }
    dest = Path(__file__).with_name('reference_questions_v2.json')
    dest.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'questions': len(result), 'by_document': dict(Counter(x['document']['id'] for x in result)),
                      'same_chunk': sum(x['source_target_chunk_overlap'] for x in result),
                      'label_check': dict(Counter(x['label_check']['status'] for x in result)),
                      'output': str(dest)}, ensure_ascii=True))

if __name__ == '__main__':
    main()
