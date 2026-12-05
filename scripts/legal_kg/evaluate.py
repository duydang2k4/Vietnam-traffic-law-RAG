"""Depth-stratified, micro-averaged citation recall and word-normalized ToER."""
from __future__ import annotations

from .graph import expand


CUTS = ("document", "article", "clause", "point", "sentence")
MODES = ("base", "parent", "cited", "combined")


def _unique_citations(citations: list[dict]) -> list[dict]:
    unique = {}
    for citation in citations:
        unique.setdefault(tuple(citation.get(key) for key in CUTS), citation)
    return list(unique.values())


def matches_at_depth(gold: dict, predicted: dict, depth: str, matching: str = "strict") -> bool:
    """Strict matching at the requested cut, as in the reference metrics.py.

    Coarse chunks are credited for the actual descendants they contain, not
    merely because an unspecified component could match any provision.
    """
    if depth not in CUTS:
        raise ValueError(f"Độ sâu không hợp lệ: {depth}")
    if matching not in {"strict", "prefix"}:
        raise ValueError(f"Quy tắc đối chiếu không hợp lệ: {matching}")
    for key in CUTS[:CUTS.index(depth) + 1]:
        left, right = gold.get(key), predicted.get(key)
        if matching == "prefix" and key != "document" and (left is None or right is None):
            continue
        if str(left).casefold() != str(right).casefold():
            return False
    return True


def _gold_for_question(graph, question: dict) -> tuple[list[dict], int]:
    if "gold_citations" in question:
        raw = question["gold_citations"]
        return (_unique_citations([c for c in raw if c.get("document") in graph.data["documents"]]),
                sum(c.get("document") not in graph.data["documents"] for c in raw))
    doc = question["document"]["source_filename"]
    targets = question["reference"]["target_node_ids"]
    if doc not in graph.data["documents"]:
        return [], len(targets)
    ids = [f"{doc}::{target}" for target in targets]
    return _unique_citations([graph.citation(i) for i in ids if i in graph.nodes]), sum(i not in graph.nodes for i in ids)


def _delivered_words(graph, chunk: dict, mode: str) -> int:
    expanded = expand(graph, chunk, mode)
    parent = next((x for x in expanded if x["relation"] == "parent"), None)
    rendered = [parent if parent else chunk]
    covered = set(rendered[0]["sentence_ids"])
    for item in expanded:
        if item["relation"] != "cited":
            continue
        target_sentences = set(item["sentence_ids"])
        if target_sentences and target_sentences <= covered:
            continue
        rendered.append(item)
        covered.update(target_sentences)
    return sum(len(item["text"].split()) for item in rendered)


def evaluate(index, questions: list[dict], *, field: str = "question", top_k: int = 5,
             retrieval_mode: str = "dense", matching: str = "strict") -> dict:
    if not index.corpus or top_k < 1:
        raise ValueError("Corpus rỗng hoặc top-k không hợp lệ.")
    if matching not in {"strict", "prefix"}:
        raise ValueError(f"Quy tắc đối chiếu không hợp lệ: {matching}")
    graph = index.graph
    mean_words = sum(len(c["text"].split()) for c in index.corpus) / len(index.corpus)
    charged = {mode: sum(_delivered_words(graph, c, mode) for c in index.corpus) / len(index.corpus)
               for mode in MODES}
    totals = {mode: {cut: [0, 0] for cut in CUTS} for mode in MODES}
    omitted = 0
    used = 0
    for question in questions:
        gold, outside = _gold_for_question(graph, question)
        omitted += outside
        if not gold:
            continue
        used += 1
        base = index.search(question[field], top_k=top_k, mode=retrieval_mode, expansion="base")
        for mode in MODES:
            predictions = []
            for result in base["results"]:
                chunk = result["chunk"]
                predictions.extend(chunk["citations"])
                for item in expand(graph, chunk, mode):
                    predictions.extend(item["citations"])
            for cut in CUTS:
                for citation in gold:
                    if citation.get(cut) is None:
                        continue
                    totals[mode][cut][1] += 1
                    if any(matches_at_depth(citation, pred, cut, matching) for pred in predictions):
                        totals[mode][cut][0] += 1
    metrics = {}
    for mode in MODES:
        metrics[mode] = {}
        for cut in CUTS:
            hits, count = totals[mode][cut]
            recall = hits / count if count else None
            metrics[mode][cut] = {"hits": hits, "gold": count, "recall": recall,
                                  "toer": 1000 * recall / mean_words if count and mean_words else None,
                                  "charged_toer": 1000 * recall / charged[mode] if count and charged[mode] else None}
    return {"question_count": len(questions), "questions_with_in_graph_gold": used,
            "out_of_graph_or_unresolved_gold": omitted, "top_k": top_k,
            "retrieval_mode": retrieval_mode, "field": field, "matching": matching,
            "mean_chunk_words": mean_words, "charged_mean_words": charged, "metrics": metrics}
