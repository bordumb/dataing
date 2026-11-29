"""Read-only smoke check for the running demo's learning integration."""

from __future__ import annotations

import asyncio
import os

import httpx

from dataing.adapters.db.app_db import AppDatabase
from dataing.adapters.memory.hindsight import HindsightMemoryIndex
from dataing.core.memory.scope import MemoryScope
from dataing.demo.learning import DATASOURCE, TENANT, USER
from dataing.services.memory import MemoryService


async def main() -> None:
    """Verify authenticated library access, dataset recall, and optional indexing."""
    async with httpx.AsyncClient(base_url="http://localhost:8000", timeout=30) as client:
        login = await client.post(
            "/api/v1/auth/login",
            json={
                "email": "demo@dataing.io",
                "password": "demo123456",
                "org_id": str(TENANT),
            },
        )
        login.raise_for_status()
        client.headers["Authorization"] = f"Bearer {login.json()['access_token']}"
        for path in ("/knowledge", "/knowledge/teams", "/knowledge/datasets", "/knowledge/status"):
            response = await client.get(f"/api/v1{path}")
            response.raise_for_status()
        status = response.json()
    db = AppDatabase(os.environ["APP_DATABASE_URL"])
    await db.connect()
    try:
        url = os.getenv("HINDSIGHT_URL", "")
        index = HindsightMemoryIndex(url, os.getenv("HINDSIGHT_API_KEY", "")) if url else None
        service = MemoryService(db, index)
        dataset = await service.repository.resolve_dataset(TENANT, DATASOURCE, "public.orders")
        if dataset is None:
            raise RuntimeError("Demo orders dataset is missing")
        usage = await service.recall(
            TENANT, dataset, "missing checkout user_id context", user_id=USER
        )
        if not usage.sources:
            raise RuntimeError("No approved demo knowledge is available to recall")
        if any(source["scope"] == "team" for source in usage.sources):
            raise RuntimeError("Shared recall included a private team reference")
        print(f"Authenticated library and dataset recall passed ({len(usage.sources)} sources).")
        if index:
            if usage.retrieval_status != "ready":
                raise RuntimeError("Hindsight recall is unavailable; check the service health")
            if status["pending"] or status["deferred"]:
                raise RuntimeError(
                    "Search indexing is still pending; retry this check after delivery"
                )
            recalled = await index.recall(
                MemoryScope(TENANT, "dataset", dataset), "missing checkout user_id context"
            )
            source_ids = {f"knowledge-{source['id']}" for source in usage.sources}
            if not any(item.get("document_id") in source_ids for item in recalled):
                raise RuntimeError(
                    "Hindsight did not return an attributable approved demo document"
                )
            print("Hindsight recall is available and the visible search outbox is delivered.")
        else:
            print("Canonical/lexical recall passed; Hindsight is disabled.")
    finally:
        await db.close()


if __name__ == "__main__":
    asyncio.run(main())
