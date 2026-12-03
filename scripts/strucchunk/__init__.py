"""Public API for structure-aware document chunking."""

from .core import StructureChunker, is_context_eligible, main

__all__ = ["StructureChunker", "is_context_eligible", "main"]
