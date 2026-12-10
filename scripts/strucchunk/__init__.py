"""StrucChunk: chunk theo điều, có breadcrumb và trích đoạn dẫn chiếu nội bộ."""

from .chunker import SPLIT_STRATEGIES, StructureChunker, build_chunks, is_context_eligible

__all__ = ["SPLIT_STRATEGIES", "StructureChunker", "build_chunks", "is_context_eligible"]
