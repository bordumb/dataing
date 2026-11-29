"""Reviewable knowledge library; Hindsight credentials never reach the browser."""

import json
from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel

from dataing.adapters.db.app_db import AppDatabase
from dataing.adapters.db.memory_repository import KnowledgeConflict, MemoryRepository
from dataing.config import settings
from dataing.core.memory.types import (
    KnowledgeDraft,
    KnowledgeEntry,
    KnowledgeKind,
    KnowledgeReview,
    KnowledgeReviewEvent,
    KnowledgeScope,
    KnowledgeUsage,
)
from dataing.entrypoints.api.deps import get_app_db
from dataing.entrypoints.api.middleware.auth import ApiKeyContext, require_scope

router = APIRouter(prefix="/knowledge", tags=["knowledge"])
AppDbDep = Annotated[AppDatabase, Depends(get_app_db)]
ReadDep = Annotated[ApiKeyContext, Depends(require_scope("read"))]
WriteDep = Annotated[ApiKeyContext, Depends(require_scope("write"))]


class KnowledgeTeam(BaseModel):
    """A team the caller can share knowledge with."""

    id: UUID
    name: str


class KnowledgeDataset(BaseModel):
    """A registered dataset in this organization."""

    id: UUID
    name: str
    native_path: str
    datasource_name: str


class KnowledgeIndexStatus(BaseModel):
    """Operational state without provider configuration or error contents."""

    semantic_search_enabled: bool
    pending: int
    deferred: int


@router.get("/status", response_model=KnowledgeIndexStatus)
async def knowledge_status(auth: ReadDep, db: AppDbDep) -> KnowledgeIndexStatus:
    """Report queued knowledge changes within the caller's visible scopes."""
    from dataing.adapters.db.memory_repository import VISIBLE

    row = await db.fetch_one(
        f"""SELECT count(*) AS pending, count(*) FILTER (WHERE o.attempts>0) AS deferred
        FROM knowledge_outbox o JOIN knowledge_entries k ON k.id=o.entry_id
        WHERE {VISIBLE} AND o.delivered_at IS NULL""",
        auth.tenant_id,
        auth.user_id,
    )
    return KnowledgeIndexStatus(
        semantic_search_enabled=bool(settings.hindsight_url),
        pending=row["pending"] if row else 0,
        deferred=row["deferred"] if row else 0,
    )


@router.get("/datasets", response_model=list[KnowledgeDataset])
async def knowledge_datasets(
    auth: ReadDep,
    db: AppDbDep,
    search: str = Query(default="", max_length=200),
) -> list[KnowledgeDataset]:
    """Search the tenant's dataset registry for a sharing scope."""
    rows = await db.fetch_all(
        """SELECT d.id,d.name,d.native_path,s.name AS datasource_name
        FROM datasets d JOIN data_sources s ON s.id=d.datasource_id
        WHERE d.tenant_id=$1 AND s.tenant_id=$1
        AND (d.native_path ILIKE '%' || $2 || '%' OR d.name ILIKE '%' || $2 || '%')
        ORDER BY s.name,d.native_path,d.id LIMIT 50""",
        auth.tenant_id,
        search,
    )
    return [KnowledgeDataset.model_validate(row) for row in rows]


def _error(error: ValueError | LookupError) -> HTTPException:
    return HTTPException(
        status_code=409 if isinstance(error, KnowledgeConflict) else 404,
        detail=str(error),
    )


@router.get("", response_model=list[KnowledgeEntry])
async def list_knowledge(
    auth: ReadDep,
    db: AppDbDep,
    status: Literal["proposed", "approved", "dismissed", "superseded", "withdrawn"] | None = None,
    dataset_id: UUID | None = None,
    investigation_id: UUID | None = None,
    search: str = Query(default="", max_length=200),
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    kind: KnowledgeKind | None = None,
    scope: KnowledgeScope | None = None,
) -> list[KnowledgeEntry]:
    """List authorized knowledge, including an explicit review queue."""
    return await MemoryRepository(db).list_entries(
        auth.tenant_id,
        auth.user_id,
        status=status,
        dataset_id=dataset_id,
        investigation_id=investigation_id,
        search=search,
        kind=kind,
        scope=scope,
        limit=limit,
        offset=offset,
    )


@router.get("/teams", response_model=list[KnowledgeTeam])
async def knowledge_teams(auth: ReadDep, db: AppDbDep) -> list[KnowledgeTeam]:
    """List membership checked sharing choices."""
    rows = await MemoryRepository(db).teams(auth.tenant_id, auth.user_id)
    return [KnowledgeTeam.model_validate(row) for row in rows]


@router.get("/investigations/{investigation_id}/used", response_model=KnowledgeUsage)
async def knowledge_used(
    investigation_id: UUID,
    auth: ReadDep,
    db: AppDbDep,
) -> KnowledgeUsage:
    """Show the exact knowledge supplied to a tenant's investigation."""
    run = await db.fetch_one(
        "SELECT id FROM investigations WHERE id=$1 AND tenant_id=$2",
        investigation_id,
        auth.tenant_id,
    )
    if not run:
        raise HTTPException(status_code=404, detail="Investigation not found")
    row = await db.fetch_one(
        """SELECT sources, retrieval_status FROM investigation_knowledge_usage
        WHERE investigation_id=$1 AND tenant_id=$2""",
        investigation_id,
        auth.tenant_id,
    )
    if not row:
        return KnowledgeUsage()
    # Usage is limited to organization/dataset sources for shared investigations.
    sources = json.loads(row["sources"]) if isinstance(row["sources"], str) else row["sources"]
    return KnowledgeUsage(sources=sources, retrieval_status=row["retrieval_status"])


@router.get("/{entry_id}", response_model=KnowledgeEntry)
async def get_knowledge(entry_id: UUID, auth: ReadDep, db: AppDbDep) -> KnowledgeEntry:
    """Read an authorized historical or current version."""
    entry = await MemoryRepository(db).get(auth.tenant_id, auth.user_id, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Knowledge not found")
    return entry


@router.get("/{entry_id}/reviews", response_model=list[KnowledgeReviewEvent])
async def knowledge_reviews(
    entry_id: UUID,
    auth: ReadDep,
    db: AppDbDep,
) -> list[KnowledgeReviewEvent]:
    """Read immutable review evidence through the current scope's authorization."""
    entry = await MemoryRepository(db).get(auth.tenant_id, auth.user_id, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Knowledge not found")
    rows = await db.fetch_all(
        """SELECT e.*, COALESCE(u.name,u.email) AS actor_name
        FROM knowledge_review_events e LEFT JOIN users u ON u.id=e.actor_id
        WHERE entry_id=$1 ORDER BY e.id DESC LIMIT 100""",
        entry_id,
    )
    return [
        KnowledgeReviewEvent.model_validate(
            {
                **row,
                "snapshot": json.loads(row["snapshot"])
                if isinstance(row["snapshot"], str)
                else row["snapshot"],
            }
        )
        for row in rows
    ]


@router.post("", response_model=KnowledgeEntry, status_code=201)
async def propose_knowledge(
    body: KnowledgeDraft,
    auth: WriteDep,
    db: AppDbDep,
) -> KnowledgeEntry:
    """Propose a business rule, lesson, or playbook for review."""
    try:
        return await MemoryRepository(db).propose(auth.tenant_id, auth.user_id, body)
    except (LookupError, KnowledgeConflict) as error:
        raise _error(error) from error


@router.patch("/{entry_id}", response_model=KnowledgeEntry)
async def edit_knowledge(
    entry_id: UUID,
    body: KnowledgeDraft,
    auth: WriteDep,
    db: AppDbDep,
    expected_edit_version: int = Query(ge=1),
) -> KnowledgeEntry:
    """Edit only an unreviewed proposal with optimistic concurrency control."""
    try:
        return await MemoryRepository(db).edit(
            auth.tenant_id,
            auth.user_id,
            entry_id,
            body,
            expected_edit_version,
        )
    except (LookupError, KnowledgeConflict) as error:
        raise _error(error) from error


@router.post("/{entry_id}/corrections", response_model=KnowledgeEntry, status_code=201)
async def correct_knowledge(
    entry_id: UUID,
    body: KnowledgeDraft,
    auth: WriteDep,
    db: AppDbDep,
) -> KnowledgeEntry:
    """Propose a replacement; the approved version remains active during review."""
    try:
        return await MemoryRepository(db).propose(
            auth.tenant_id,
            auth.user_id,
            body,
            supersedes_id=entry_id,
        )
    except (LookupError, KnowledgeConflict) as error:
        raise _error(error) from error


@router.post("/{entry_id}/review", response_model=KnowledgeEntry)
async def review_knowledge(
    entry_id: UUID,
    body: KnowledgeReview,
    auth: WriteDep,
    db: AppDbDep,
) -> KnowledgeEntry:
    """Approve an exact version, dismiss a proposal, or withdraw an approved lesson."""
    try:
        return await MemoryRepository(db).review(
            auth.tenant_id,
            auth.user_id,
            entry_id,
            body.decision,
            body.expected_edit_version,
        )
    except (LookupError, KnowledgeConflict) as error:
        raise _error(error) from error
