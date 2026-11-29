"""Seed fixture-backed knowledge without overwriting demo users' decisions."""

from __future__ import annotations

import asyncio
import json
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any
from uuid import UUID

import asyncpg

from dataing.adapters.datasource.encryption import decrypt_config, encrypt_config
from dataing.adapters.db.app_db import AppDatabase
from dataing.adapters.db.memory_repository import MemoryRepository
from dataing.core.memory.types import KnowledgeDraft

TENANT = UUID("00000000-0000-0000-0000-000000000001")
USER = UUID("00000000-0000-0000-0000-000000000002")
TEAM = UUID("00000000-0000-0000-0000-000000000003")
DATASOURCE = UUID("00000000-0000-0000-0000-000000000071")


class _SeedDatabase(AppDatabase):
    """Run canonical repository operations inside one seed transaction."""

    def __init__(self, connection: asyncpg.Connection) -> None:
        """Bind the transaction's connection."""
        super().__init__("")
        self.connection = connection

    @asynccontextmanager
    async def acquire(self) -> AsyncIterator[asyncpg.Connection]:
        """Reuse the outer transaction; repository transactions become savepoints."""
        yield self.connection


async def seed_learning(db: AppDatabase, manifest: dict[str, Any]) -> None:
    """Register the demo source and seed each knowledge example exactly once."""
    config = {
        "host": "duckdb",
        "port": 5432,
        "database": "demo",
        "username": "demo",
        "password": "demo",
        "ssl_mode": "disable",
    }
    async with db.acquire() as conn, conn.transaction():
        # Serializes overlapping demo starts; nothing is committed on a failed review.
        await conn.execute("SELECT pg_advisory_xact_lock(710071)")
        await conn.execute(
            """INSERT INTO data_sources
            (id,tenant_id,name,type,connection_config_encrypted,is_default)
            VALUES ($1,$2,'E-Commerce Demo','postgresql',$3,
                NOT EXISTS(SELECT 1 FROM data_sources WHERE tenant_id=$2 AND is_default))
            ON CONFLICT(id) DO NOTHING""",
            DATASOURCE,
            TENANT,
            encrypt_config(config),
        )
        stored = await conn.fetchval(
            "SELECT connection_config_encrypted FROM data_sources WHERE id=$1 AND tenant_id=$2",
            DATASOURCE,
            TENANT,
        )
        if not stored:
            raise ValueError("Demo datasource identity is already used by another organization")
        # Fail early on accidental key rotation, keeping existing records untouched.
        decrypt_config(stored)
        await conn.execute(
            """INSERT INTO team_members(team_id,user_id) VALUES ($1,$2)
            ON CONFLICT DO NOTHING""",
            TEAM,
            USER,
        )
        datasets: dict[str, UUID] = {}
        for name in manifest["tables"]:
            dataset_id = await conn.fetchval(
                """INSERT INTO datasets
                (tenant_id,datasource_id,native_path,name,schema_name,catalog_name)
                VALUES($1,$2,$3,$4,'public','demo')
                ON CONFLICT(datasource_id,native_path) DO NOTHING RETURNING id""",
                TENANT,
                DATASOURCE,
                f"public.{name}",
                name,
            )
            if dataset_id is None:
                dataset_id = await conn.fetchval(
                    "SELECT id FROM datasets WHERE datasource_id=$1 AND native_path=$2",
                    DATASOURCE,
                    f"public.{name}",
                )
            datasets[name] = dataset_id
        examples = [
            (
                "orders-user-context",
                True,
                KnowledgeDraft(
                    kind="business_rule",
                    title="Demo orders require user context",
                    content=(
                        "Demo fixture business rule: orders.user_id should identify "
                        "a user in users. "
                        "The null_spike fixture intentionally breaks this relationship. "
                        "Measure NULL user_id separately from non-NULL orphaned references; "
                        "compare daily rates and client platform before attributing a cause."
                    ),
                    scope="dataset",
                    dataset_id=datasets["orders"],
                ),
            ),
            (
                "shared-null-playbook",
                True,
                KnowledgeDraft(
                    kind="playbook",
                    title="Demo playbook: investigate missing user context",
                    content=(
                        "For missing user_id in orders, compare daily NULL rates "
                        "by client platform, inspect deployment timing, and check "
                        "whether other checkout fields changed. "
                        "Confirm the current cause using SQL and release evidence. This demo "
                        "playbook can be reused by every team in this organization."
                    ),
                    scope="organization",
                ),
            ),
            (
                "team-checkout-handoff",
                True,
                KnowledgeDraft(
                    kind="playbook",
                    title="Demo Data Team checkout handoff",
                    content=(
                        "Demo team practice: when investigating checkout user context, hand off "
                        "the affected time window, platform comparison, and evidence queries to "
                        "the checkout owner. Verify the fix with fresh data. This team reference "
                        "is available in private scratch conversations to team members."
                    ),
                    scope="team",
                    team_id=TEAM,
                ),
            ),
            (
                "fixture-null-lesson",
                False,
                KnowledgeDraft(
                    kind="lesson",
                    title="Demo lesson awaiting review: mobile checkout NULL spike",
                    content=(
                        "Synthetic fixture lesson: " + manifest["anomalies"][0]["root_cause"] + ". "
                        "Compare mobile and web orders and deployment timing before applying "
                        "this explanation to a new incident. Review and edit this proposal "
                        "before making it reusable. This example comes from fixture ground "
                        "truth, not a completed live investigation."
                    ),
                    scope="dataset",
                    dataset_id=datasets["orders"],
                ),
            ),
        ]
        repository = MemoryRepository(_SeedDatabase(conn))
        for marker, approve, draft in examples:
            exists = await conn.fetchval(
                """SELECT 1 FROM knowledge_entries WHERE tenant_id=$1
                AND source_snapshot->>'demo_seed'=$2""",
                TENANT,
                marker,
            )
            if exists:
                continue
            entry = await repository.propose(TENANT, USER, draft)
            await conn.execute(
                "UPDATE knowledge_entries SET source_snapshot=$2::jsonb WHERE id=$1",
                entry.id,
                json.dumps({"demo_seed": marker, "fixture": "null_spike"}),
            )
            if approve:
                await repository.review(TENANT, USER, entry.id, "approve", entry.edit_version)


async def main() -> None:
    """Run after schema and demo auth migrations, before the API and worker."""
    db = AppDatabase(os.environ["APP_DATABASE_URL"])
    await db.connect()
    try:
        manifest = json.loads(Path("/demo-manifest.json").read_text())
        await seed_learning(db, manifest)
        print("Demo datasource and reviewed knowledge ready (existing decisions preserved).")
    finally:
        await db.close()


if __name__ == "__main__":
    asyncio.run(main())
