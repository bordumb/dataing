"""Requeue the canonical memory projection for one explicitly selected tenant."""

import argparse
import asyncio
from uuid import UUID

from dataing.adapters.db.app_db import AppDatabase
from dataing.config import settings


async def reindex(tenant_id: UUID) -> None:
    """Rebuild approved documents and remove every non-approved historical version."""
    db = AppDatabase(settings.app_database_url)
    await db.connect()
    try:
        result = await db.execute(
            """INSERT INTO knowledge_outbox(entry_id,operation)
            SELECT id, CASE WHEN status='approved' THEN 'retain' ELSE 'delete' END
            FROM knowledge_entries WHERE tenant_id=$1
            ON CONFLICT(entry_id,operation) DO UPDATE SET
                delivered_at=NULL, available_at=NOW(), attempts=0, last_error=NULL""",
            tenant_id,
        )
        print(f"Queued canonical projection for {tenant_id}: {result}")
    finally:
        await db.close()


def main() -> None:
    """Require a tenant id so maintenance never accidentally spans organizations."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tenant_id", type=UUID)
    args = parser.parse_args()
    asyncio.run(reindex(args.tenant_id))


if __name__ == "__main__":
    main()
