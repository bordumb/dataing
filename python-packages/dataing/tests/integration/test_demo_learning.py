"""Exercise demo seeds against the actual migrated PostgreSQL schema."""

import json
from collections.abc import AsyncIterator, Callable
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest
from cryptography.fernet import Fernet

from dataing.adapters.db.app_db import AppDatabase
from dataing.adapters.db.memory_repository import MemoryRepository
from dataing.demo.learning import DATASOURCE, TEAM, TENANT, USER, seed_learning
from dataing.services.memory import MemoryService
from dataing.temporal.activities.memory import make_memory_activities

pytestmark = pytest.mark.integration


@pytest.fixture
async def seeded_demo_db(
    empty_dsn: str,
    migrate: Callable[..., CompletedProcess[str]],
) -> AsyncIterator[AppDatabase]:
    """Apply demo seeds in an isolated database for this test."""
    result = migrate(empty_dsn, INCLUDE_SEEDS="true")
    assert result.returncode == 0, result.stdout + result.stderr
    db = AppDatabase(dsn=empty_dsn)
    await db.connect()
    try:
        yield db
    finally:
        await db.close()


async def test_demo_learning_review_recall_and_restart(
    seeded_demo_db: AppDatabase,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Seed real approvals, exclude drafts/private scopes, and preserve withdrawal."""
    monkeypatch.setenv("DATADR_ENCRYPTION_KEY", Fernet.generate_key().decode())
    manifest_path = Path(__file__).resolve().parents[4] / "demo/fixtures/null_spike/manifest.json"
    manifest = json.loads(manifest_path.read_text())
    await seed_learning(seeded_demo_db, manifest)
    repository = MemoryRepository(seeded_demo_db)
    entries = await repository.list_entries(TENANT, USER)
    assert len(entries) == 4
    assert {entry.scope for entry in entries} == {"dataset", "organization", "team"}
    assert sum(entry.status == "approved" for entry in entries) == 3
    assert len(await seeded_demo_db.fetch_all("SELECT * FROM knowledge_review_events")) == 3
    assert len(await seeded_demo_db.fetch_all("SELECT * FROM knowledge_outbox")) == 3
    assert await repository.teams(TENANT, USER) == [{"id": TEAM, "name": "Data Team"}]
    dataset = await repository.resolve_dataset(TENANT, DATASOURCE, "public.orders")
    assert dataset
    service = MemoryService(seeded_demo_db)
    shared = await service.recall(TENANT, dataset, "checkout user_id missing context", user_id=USER)
    assert shared.retrieval_status == "disabled"
    assert {source["scope"] for source in shared.sources} == {"dataset", "organization"}
    assert all("awaiting review" not in source["title"] for source in shared.sources)
    private = await service.recall(
        TENANT,
        dataset,
        "checkout handoff",
        user_id=USER,
        include_teams=True,
    )
    assert "team" in {source["scope"] for source in private.sources}
    assert not (await service.recall(uuid4(), dataset, "checkout user_id")).sources
    assert not any(entry.scope == "team" for entry in await repository.list_entries(TENANT, None))
    rule = next(entry for entry in entries if entry.kind == "business_rule")
    await repository.review(TENANT, USER, rule.id, "withdraw", rule.edit_version)
    await seed_learning(seeded_demo_db, manifest)
    after = await repository.list_entries(TENANT, USER)
    assert len(after) == 4
    assert next(entry for entry in after if entry.id == rule.id).status == "withdrawn"
    assert len(await seeded_demo_db.fetch_all("SELECT * FROM knowledge_review_events")) == 4
    recall = await service.recall(TENANT, dataset, "checkout user_id missing context")
    assert str(rule.id) not in {source["id"] for source in recall.sources}

    # Provider outages leave durable events; retry uses the current canonical status.
    index = AsyncMock()
    index.retain.side_effect = ConnectionError("provider unavailable")
    index.delete.side_effect = ConnectionError("provider unavailable")
    indexed_service = MemoryService(seeded_demo_db, index)
    monkeypatch.setattr("dataing.temporal.activities.memory.activity.heartbeat", lambda: None)
    deliver = make_memory_activities(indexed_service)[1]
    assert await deliver() == 0
    queued = await seeded_demo_db.fetch_all("SELECT * FROM knowledge_outbox")
    assert len(queued) == 4
    assert all(event["attempts"] == 1 and event["delivered_at"] is None for event in queued)
    index.reset_mock(side_effect=True)
    await seeded_demo_db.execute("UPDATE knowledge_outbox SET available_at=NOW()")
    assert await deliver() == 4
    assert index.retain.await_count == 2
    assert index.delete.await_count == 2
    assert all(call.args[1].status == "approved" for call in index.retain.await_args_list)
    delivered = await seeded_demo_db.fetch_all("SELECT * FROM knowledge_outbox")
    assert all(
        event["delivered_at"] is not None and event["last_error"] is None for event in delivered
    )
    index.recall.return_value = [{"document_id": f"knowledge-{rule.id}"}]
    ranked = await indexed_service.recall(TENANT, dataset, "checkout user_id")
    assert str(rule.id) not in {source["id"] for source in ranked.sources}

    # Deleting a scope exercises the migration's withdrawal trigger and outbox cleanup.
    await seeded_demo_db.execute("DELETE FROM datasets WHERE id=$1", dataset)
    after_delete = await repository.list_entries(TENANT, USER)
    assert all(entry.status == "withdrawn" for entry in after_delete if entry.scope == "dataset")
