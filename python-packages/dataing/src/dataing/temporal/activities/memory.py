"""Optional recall and durable outbox delivery, outside workflow determinism."""

import asyncio
import logging
from typing import Any
from uuid import UUID

import asyncpg
from temporalio import activity

from dataing.adapters.db.memory_repository import entry_from_row
from dataing.core.memory.interfaces import MemoryIndex
from dataing.core.memory.scope import MemoryScope
from dataing.core.memory.types import KnowledgeEntry
from dataing.services.memory import HINT_INSTRUCTION, MemoryService, entry_scope

logger = logging.getLogger(__name__)


async def _project(
    index: MemoryIndex,
    conn: asyncpg.Connection,
    entry: KnowledgeEntry,
    scope: MemoryScope,
    operation: str,
) -> None:
    """Deliver a version and clean up a withdrawal that raced with its indexing."""
    if operation == "retain" and entry.status == "approved":
        await index.retain(scope, entry)
        current = await conn.fetchval(
            "SELECT status FROM knowledge_entries WHERE id=$1",
            entry.id,
        )
        if current != "approved":
            await index.delete(scope, entry)
    else:
        await index.delete(scope, entry)


def make_memory_activities(service: MemoryService) -> list[Any]:
    """Bind recall and delivery to the worker's canonical store and search client."""

    @activity.defn(name="recall_investigation_knowledge")
    async def recall_investigation_knowledge(investigation_id: str) -> dict[str, Any]:
        """Offer past knowledge as hints without failing an investigation on outages."""
        try:
            usage = await asyncio.wait_for(
                service.for_investigation(UUID(investigation_id)),
                timeout=20,
            )
            return {
                "matched_patterns": [
                    {
                        "knowledge_id": source["id"],
                        "description": (
                            f"{HINT_INSTRUCTION}\n{source['title']}\n{source['content']}"
                        ),
                    }
                    for source in usage.sources
                ]
            }
        except Exception:
            logger.warning("Could not load reviewed investigation knowledge")
            return {"matched_patterns": []}

    @activity.defn(name="deliver_knowledge_outbox")
    async def deliver_knowledge_outbox() -> int:
        """Deliver one batch with row locks, idempotent documents, and durable retries."""
        index = service.index
        if index is None:
            return 0
        delivered = 0
        # One transaction per event; a crashed worker rolls back the claim. Row
        # locks serialize delivery without making network IO hold knowledge locks.
        for _ in range(10):
            activity.heartbeat()
            async with service.db.acquire() as conn, conn.transaction():
                event = await conn.fetchrow(
                    """SELECT * FROM knowledge_outbox WHERE delivered_at IS NULL
                    AND available_at <= NOW() ORDER BY id FOR UPDATE SKIP LOCKED LIMIT 1"""
                )
                if not event:
                    break
                row = await conn.fetchrow(
                    "SELECT * FROM knowledge_entries WHERE id=$1",
                    event["entry_id"],
                )
                entry = entry_from_row(row)
                scope = entry_scope(row["tenant_id"], entry)
                try:
                    # Heartbeat for provisioning, extraction, AND slow deletion.
                    # The wall-clock deadline also bounds an abandoned row claim.
                    pending = asyncio.create_task(
                        asyncio.wait_for(
                            _project(index, conn, entry, scope, event["operation"]),
                            timeout=240,
                        )
                    )
                    try:
                        while not pending.done():
                            await asyncio.wait({pending}, timeout=10)
                            activity.heartbeat()
                        await pending
                    finally:
                        if not pending.done():
                            pending.cancel()
                            await asyncio.gather(pending, return_exceptions=True)
                    await conn.execute(
                        """UPDATE knowledge_outbox SET delivered_at=NOW(), last_error=NULL,
                        attempts=attempts+1 WHERE id=$1""",
                        event["id"],
                    )
                    delivered += 1
                except Exception as error:
                    # Keep provider responses and credentials out of logs and UI.
                    await conn.execute(
                        """UPDATE knowledge_outbox SET attempts=attempts+1, last_error=$2,
                        available_at=NOW() + make_interval(secs => $3) WHERE id=$1""",
                        event["id"],
                        type(error).__name__,
                        float(min(3600, 30 * 2 ** min(event["attempts"], 7))),
                    )
                    logger.warning("Knowledge indexing deferred; the outbox will retry")
        return delivered

    return [recall_investigation_knowledge, deliver_knowledge_outbox]
