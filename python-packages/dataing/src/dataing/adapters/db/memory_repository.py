"""Canonical knowledge, access checks, and transactional search delivery."""

from __future__ import annotations

import json
from typing import Any
from uuid import UUID

import asyncpg

from dataing.adapters.db.app_db import AppDatabase
from dataing.core.memory.types import KnowledgeDraft, KnowledgeEntry

# Team membership is checked live, even for old snapshots or caller supplied ids.
VISIBLE = """k.tenant_id = $1 AND (k.scope != 'team' OR EXISTS (
    SELECT 1 FROM teams t JOIN team_members tm ON tm.team_id = t.id
    WHERE t.id = k.team_id AND t.org_id = $1 AND tm.user_id = $2))"""
SELECT_ENTRY = """SELECT k.*, d.name AS dataset_name, t.name AS team_name,
    COALESCE(u.name, u.email) AS reviewer_name
    FROM knowledge_entries k LEFT JOIN datasets d ON d.id = k.dataset_id
    LEFT JOIN teams t ON t.id = k.team_id LEFT JOIN users u ON u.id = k.reviewed_by"""


def object_json(value: Any) -> dict[str, Any]:
    """Decode a JSONB object from asyncpg's default codec."""
    if isinstance(value, str):
        value = json.loads(value)
    return dict(value) if isinstance(value, dict) else {}


def entry_from_row(row: Any) -> KnowledgeEntry:
    """Convert a database version to its public shape."""
    data = dict(row)
    data["source_snapshot"] = object_json(data["source_snapshot"])
    return KnowledgeEntry.model_validate(data)


class KnowledgeConflict(ValueError):
    """A version changed, or its source no longer supports approval."""


class MemoryRepository:
    """Own reviewed knowledge; never trust search results as authorization."""

    def __init__(self, db: AppDatabase) -> None:
        """Bind the application database."""
        self.db = db

    async def teams(self, tenant_id: UUID, user_id: UUID | None) -> list[dict[str, Any]]:
        """List the caller's team scopes only."""
        return await self.db.fetch_all(
            """SELECT t.id, t.name FROM teams t JOIN team_members tm ON tm.team_id = t.id
            WHERE t.org_id = $1 AND tm.user_id = $2 ORDER BY t.name""",
            tenant_id,
            user_id,
        )

    async def list_entries(
        self,
        tenant_id: UUID,
        user_id: UUID | None,
        *,
        status: str | None = None,
        dataset_id: UUID | None = None,
        investigation_id: UUID | None = None,
        search: str = "",
        kind: str | None = None,
        scope: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[KnowledgeEntry]:
        """Browse authorized versions with bounded pagination."""
        rows = await self.db.fetch_all(
            f"""{SELECT_ENTRY} WHERE {VISIBLE}
            AND ($3::text IS NULL OR k.status = $3)
            AND ($4::uuid IS NULL OR k.dataset_id = $4)
            AND ($5::uuid IS NULL OR k.source_investigation_id = $5)
            AND ($6 = '' OR k.title ILIKE '%' || $6 || '%'
                OR k.content ILIKE '%' || $6 || '%')
            AND ($9::text IS NULL OR k.kind = $9)
            AND ($10::text IS NULL OR k.scope = $10)
            ORDER BY k.created_at DESC, k.id LIMIT $7 OFFSET $8""",
            tenant_id,
            user_id,
            status,
            dataset_id,
            investigation_id,
            search,
            limit,
            offset,
            kind,
            scope,
        )
        return [entry_from_row(row) for row in rows]

    async def get(
        self,
        tenant_id: UUID,
        user_id: UUID | None,
        entry_id: UUID,
    ) -> KnowledgeEntry | None:
        """Read a version only if its scope is visible."""
        row = await self.db.fetch_one(
            f"{SELECT_ENTRY} WHERE {VISIBLE} AND k.id = $3",
            tenant_id,
            user_id,
            entry_id,
        )
        return entry_from_row(row) if row else None

    async def validate_scope(
        self,
        conn: asyncpg.Connection,
        tenant_id: UUID,
        user_id: UUID | None,
        draft: KnowledgeDraft,
    ) -> None:
        """Validate referenced resources against trusted identity."""
        if draft.scope == "dataset":
            exists = await conn.fetchval(
                """SELECT 1 FROM datasets WHERE id = $1 AND tenant_id = $2
                FOR KEY SHARE""",
                draft.dataset_id,
                tenant_id,
            )
        elif draft.scope == "team":
            exists = await conn.fetchval(
                """SELECT 1 FROM teams t JOIN team_members tm ON tm.team_id = t.id
                WHERE t.id = $1 AND t.org_id = $2 AND tm.user_id = $3
                FOR KEY SHARE OF t, tm""",
                draft.team_id,
                tenant_id,
                user_id,
            )
        else:
            return
        if not exists:
            raise LookupError("Knowledge scope not found")

    async def propose(
        self,
        tenant_id: UUID,
        user_id: UUID | None,
        draft: KnowledgeDraft,
        *,
        supersedes_id: UUID | None = None,
    ) -> KnowledgeEntry:
        """Save a new proposal or immutable correction of an approved version."""
        async with self.db.acquire() as conn, conn.transaction():
            await self.validate_scope(conn, tenant_id, user_id, draft)
            prior = None
            if supersedes_id:
                prior = await conn.fetchrow(
                    f"SELECT k.* FROM knowledge_entries k WHERE {VISIBLE} AND k.id = $3 FOR UPDATE",
                    tenant_id,
                    user_id,
                    supersedes_id,
                )
                if not prior:
                    raise LookupError("Knowledge not found")
                if prior["status"] != "approved":
                    raise KnowledgeConflict("Only an approved version can be corrected")
                pending = await conn.fetchval(
                    """SELECT id FROM knowledge_entries WHERE supersedes_id = $1
                    AND status = 'proposed'""",
                    supersedes_id,
                )
                if pending:
                    raise KnowledgeConflict("A correction is already awaiting review")
                # Publication to a broader audience must be deliberate: the edited text
                # is public to that scope, but never copy restricted source snapshots.
                if prior["scope"] == "team" and (
                    draft.scope != "team" or draft.team_id != prior["team_id"]
                ):
                    raise KnowledgeConflict("Create a new lesson to publish outside this team")
            row = await conn.fetchrow(
                """INSERT INTO knowledge_entries
                (tenant_id, kind, title, content, scope, dataset_id, team_id, created_by,
                 revision, supersedes_id, source_investigation_id, source_issue_id,
                 source_snapshot)
                VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13::jsonb) RETURNING *""",
                tenant_id,
                draft.kind,
                draft.title,
                draft.content,
                draft.scope,
                draft.dataset_id,
                draft.team_id,
                user_id,
                prior["revision"] + 1 if prior else 1,
                supersedes_id,
                prior["source_investigation_id"] if prior else None,
                prior["source_issue_id"] if prior else None,
                json.dumps(object_json(prior["source_snapshot"])) if prior else "{}",
            )
        return entry_from_row(row)

    async def edit(
        self,
        tenant_id: UUID,
        user_id: UUID | None,
        entry_id: UUID,
        draft: KnowledgeDraft,
        expected_edit_version: int,
    ) -> KnowledgeEntry:
        """Edit a proposal; approved text can only change through a correction."""
        async with self.db.acquire() as conn, conn.transaction():
            await self.validate_scope(conn, tenant_id, user_id, draft)
            row = await conn.fetchrow(
                f"SELECT k.* FROM knowledge_entries k WHERE {VISIBLE} AND k.id = $3 FOR UPDATE",
                tenant_id,
                user_id,
                entry_id,
            )
            if not row:
                raise LookupError("Knowledge not found")
            if row["status"] != "proposed":
                raise KnowledgeConflict("This version has already been reviewed")
            if row["edit_version"] != expected_edit_version:
                raise KnowledgeConflict("The proposal changed; reload it before saving")
            if row["scope"] == "team" and (
                draft.scope != "team" or draft.team_id != row["team_id"]
            ):
                raise KnowledgeConflict("Create a new lesson to publish outside this team")
            updated = await conn.fetchrow(
                """UPDATE knowledge_entries SET kind=$2, title=$3, content=$4,
                scope=$5, dataset_id=$6, team_id=$7, edit_version=edit_version+1
                WHERE id=$1 RETURNING *""",
                entry_id,
                draft.kind,
                draft.title,
                draft.content,
                draft.scope,
                draft.dataset_id,
                draft.team_id,
            )
        return entry_from_row(updated)

    async def review(
        self,
        tenant_id: UUID,
        user_id: UUID | None,
        entry_id: UUID,
        decision: str,
        expected_edit_version: int,
    ) -> KnowledgeEntry:
        """Review atomically with an outbox event and invalidate superseded text."""
        async with self.db.acquire() as conn, conn.transaction():
            # Lock the run before the knowledge row, matching outcome review's order.
            candidate = await conn.fetchrow(
                f"SELECT k.* FROM knowledge_entries k WHERE {VISIBLE} AND k.id=$3",
                tenant_id,
                user_id,
                entry_id,
            )
            if not candidate:
                raise LookupError("Knowledge not found")
            source_id = candidate["source_investigation_id"]
            if decision == "approve":
                await self.validate_scope(
                    conn,
                    tenant_id,
                    user_id,
                    KnowledgeDraft.model_validate(dict(candidate)),
                )
            if source_id:
                verdict = await conn.fetchval(
                    """SELECT outcome_verdict FROM issue_investigation_runs
                    WHERE investigation_id=$1 FOR UPDATE""",
                    source_id,
                )
                if decision == "approve" and verdict != "confirmed":
                    raise KnowledgeConflict("Confirm the source outcome before approving")
            row = await conn.fetchrow(
                f"SELECT k.* FROM knowledge_entries k WHERE {VISIBLE} AND k.id=$3 FOR UPDATE",
                tenant_id,
                user_id,
                entry_id,
            )
            if not row:
                raise LookupError("Knowledge not found")
            if row["edit_version"] != expected_edit_version:
                raise KnowledgeConflict("The proposal changed; reload it before reviewing")
            target = {"approve": "approved", "dismiss": "dismissed", "withdraw": "withdrawn"}[
                decision
            ]
            if row["status"] == target:
                return entry_from_row(row)
            expected = "approved" if decision == "withdraw" else "proposed"
            if row["status"] != expected:
                raise KnowledgeConflict("This version has already been reviewed")
            if decision == "approve" and row["supersedes_id"]:
                prior = await conn.fetchrow(
                    f"SELECT k.* FROM knowledge_entries k WHERE {VISIBLE} AND k.id=$3 FOR UPDATE",
                    tenant_id,
                    user_id,
                    row["supersedes_id"],
                )
                reinstating = bool(source_id and prior and prior["status"] == "withdrawn")
                if not prior or (prior["status"] != "approved" and not reinstating):
                    raise KnowledgeConflict("The previous version is no longer approved")
                if not reinstating:
                    superseded = await conn.fetchrow(
                        """UPDATE knowledge_entries SET status='superseded'
                        WHERE id=$1 RETURNING *""",
                        prior["id"],
                    )
                    await self.record_review(conn, superseded, user_id)
                await self.enqueue(conn, prior["id"], "delete")
            updated = await conn.fetchrow(
                """UPDATE knowledge_entries SET status=$2, reviewed_by=$3, reviewed_at=NOW()
                WHERE id=$1 RETURNING *""",
                entry_id,
                target,
                user_id,
            )
            if decision != "dismiss":
                await self.enqueue(conn, entry_id, "retain" if decision == "approve" else "delete")
            await self.record_review(conn, updated, user_id)
        return entry_from_row(updated)

    @staticmethod
    async def record_review(
        conn: asyncpg.Connection,
        row: Any,
        actor_id: UUID | None,
        note: str | None = None,
    ) -> None:
        """Preserve the reviewed text and scope in an append-only audit record."""
        snapshot = {
            key: str(row[key]) if isinstance(row[key], UUID) else row[key]
            for key in (
                "title",
                "content",
                "kind",
                "scope",
                "dataset_id",
                "team_id",
                "revision",
                "edit_version",
            )
        }
        await conn.execute(
            """INSERT INTO knowledge_review_events(entry_id,decision,actor_id,snapshot,note)
            VALUES ($1,$2,$3,$4::jsonb,$5)""",
            row["id"],
            row["status"],
            actor_id,
            json.dumps(snapshot),
            note,
        )

    @staticmethod
    async def enqueue(conn: asyncpg.Connection, entry_id: UUID, operation: str) -> None:
        """Queue an idempotent projection change in the caller's transaction."""
        # A version can be approved only once. Existing delivery events remain
        # valid, including ones currently locked by a slow provider request.
        # Read first so review doesn't wait for that delivery lock unnecessarily.
        if await conn.fetchval(
            "SELECT 1 FROM knowledge_outbox WHERE entry_id=$1 AND operation=$2",
            entry_id,
            operation,
        ):
            return
        await conn.execute(
            """INSERT INTO knowledge_outbox(entry_id, operation) VALUES ($1,$2)
            ON CONFLICT(entry_id, operation) DO NOTHING""",
            entry_id,
            operation,
        )

    async def resolve_dataset(
        self,
        tenant_id: UUID,
        datasource_id: UUID | None,
        reference: str,
        conn: asyncpg.Connection | None = None,
    ) -> UUID | None:
        """Resolve a unique registered dataset within an explicit datasource."""
        if not datasource_id or not reference:
            return None
        query = """SELECT id FROM datasets WHERE tenant_id=$1 AND datasource_id=$2
            AND (id::text=$3 OR lower(native_path)=lower($3) OR lower(name)=lower($3))
            LIMIT 2"""
        if conn:
            query += " FOR KEY SHARE"
        rows = (
            await conn.fetch(query, tenant_id, datasource_id, reference)
            if conn
            else await self.db.fetch_all(query, tenant_id, datasource_id, reference)
        )
        return rows[0]["id"] if len(rows) == 1 else None

    async def review_outcome(
        self,
        tenant_id: UUID,
        investigation_id: UUID,
        user_id: UUID | None,
        verdict: str,
        note: str | None,
    ) -> dict[str, Any]:
        """Review a source and propose/withdraw its lessons in the same transaction."""
        async with self.db.acquire() as conn, conn.transaction():
            run = await conn.fetchrow(
                """SELECT r.id, r.issue_id, inv.outcome, inv.alert, i.title, t.kind AS thread_kind
                FROM issue_investigation_runs r JOIN issues i ON i.id=r.issue_id
                JOIN investigations inv ON inv.id=r.investigation_id
                LEFT JOIN issue_threads t ON t.id=r.source_thread_id
                WHERE r.investigation_id=$1 AND i.tenant_id=$2 AND inv.tenant_id=$2
                FOR UPDATE OF r""",
                investigation_id,
                tenant_id,
            )
            if not run:
                raise LookupError("Investigation run not found")
            outcome = object_json(run["outcome"])
            if not outcome or outcome.get("status") == "failed":
                raise KnowledgeConflict("The investigation has no completed outcome")
            await conn.execute(
                """UPDATE issue_investigation_runs SET outcome_verdict=$2, outcome_note=$3,
                outcome_reviewed_by=$4, outcome_reviewed_at=NOW() WHERE id=$1""",
                run["id"],
                verdict,
                note,
                user_id,
            )
            if verdict == "rejected":
                withdrawn = await conn.fetch(
                    """UPDATE knowledge_entries SET status='withdrawn', reviewed_by=$3,
                    reviewed_at=NOW() WHERE tenant_id=$1 AND source_investigation_id=$2
                    AND status IN ('approved','proposed','superseded') RETURNING *""",
                    tenant_id,
                    investigation_id,
                    user_id,
                )
                for row in withdrawn:
                    await self.enqueue(conn, row["id"], "delete")
                    await self.record_review(conn, row, user_id, note)
            elif run["thread_kind"] != "scratch" and outcome.get("root_cause"):
                alert = object_json(run["alert"])
                try:
                    datasource_id = UUID(alert.get("datasource_id", ""))
                except (ValueError, TypeError):
                    datasource_id = None
                refs = alert.get("dataset_ids") or []
                dataset_id = await self.resolve_dataset(
                    tenant_id,
                    datasource_id,
                    str(refs[0]) if refs else "",
                    conn,
                )
                # The proposal is only a reusable conclusion. Full query evidence stays
                # in the run, and never enters search automatically.
                recommendations = outcome.get("recommendations") or []
                content = str(outcome["root_cause"])
                if recommendations:
                    content += "\n\nChecks and response:\n" + "\n".join(
                        f"- {item}" for item in recommendations
                    )
                prior = await conn.fetchrow(
                    """SELECT * FROM knowledge_entries WHERE tenant_id=$1
                    AND source_investigation_id=$2 ORDER BY revision DESC, created_at DESC
                    LIMIT 1""",
                    tenant_id,
                    investigation_id,
                )
                if prior and prior["status"] != "withdrawn":
                    return dict(run)
                await conn.execute(
                    """INSERT INTO knowledge_entries(tenant_id, kind, title, content, scope,
                    dataset_id, source_investigation_id, source_issue_id, source_snapshot,
                    created_by, supersedes_id, revision, team_id)
                    VALUES ($1,'lesson',$2,$3,$4,$5,$6,$7,$8::jsonb,$9,$10,$11,$12)
                    ON CONFLICT DO NOTHING""",
                    tenant_id,
                    f"Lesson: {run['title']}"[:200],
                    content[:12000],
                    prior["scope"] if prior else "dataset" if dataset_id else "organization",
                    prior["dataset_id"] if prior else dataset_id,
                    investigation_id,
                    run["issue_id"],
                    json.dumps(
                        {
                            "investigation_id": str(investigation_id),
                            "issue_id": str(run["issue_id"]),
                            "root_cause": outcome["root_cause"],
                            "review_note": note,
                        }
                    ),
                    user_id,
                    prior["id"] if prior else None,
                    prior["revision"] + 1 if prior else 1,
                    prior["team_id"] if prior else None,
                )
        return dict(run)
