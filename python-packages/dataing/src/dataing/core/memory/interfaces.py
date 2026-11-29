"""The small projection boundary that a memory provider must implement."""

from typing import Any, Protocol

from dataing.core.memory.scope import MemoryScope
from dataing.core.memory.types import KnowledgeEntry


class MemoryIndex(Protocol):
    """Optional search projection; never the source of permissions or approval."""

    async def retain(self, scope: MemoryScope, entry: KnowledgeEntry) -> None:
        """Index one approved canonical version idempotently."""
        ...

    async def delete(self, scope: MemoryScope, entry: KnowledgeEntry) -> None:
        """Remove a withdrawn or superseded document."""
        ...

    async def recall(self, scope: MemoryScope, query: str) -> list[dict[str, Any]]:
        """Rank facts in an explicitly isolated scope."""
        ...
