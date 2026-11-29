"""Canonical knowledge contracts, independent of the search provider."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator, model_validator

KnowledgeKind = Literal["business_rule", "lesson", "playbook"]
KnowledgeScope = Literal["dataset", "team", "organization"]
KnowledgeStatus = Literal["proposed", "approved", "dismissed", "superseded", "withdrawn"]


class KnowledgeDraft(BaseModel):
    """A reviewable proposal; saving never approves it."""

    kind: KnowledgeKind = "lesson"
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1, max_length=12000)
    scope: KnowledgeScope = "organization"
    dataset_id: UUID | None = None
    team_id: UUID | None = None

    @field_validator("title", "content")
    @classmethod
    def strip_text(cls, value: str) -> str:
        """Reject blank proposals."""
        value = value.strip()
        if not value:
            raise ValueError("Knowledge must contain text")
        return value

    @model_validator(mode="after")
    def validate_scope(self) -> "KnowledgeDraft":
        """Require exactly the resource matching the sharing scope."""
        if self.scope == "dataset" and self.dataset_id and not self.team_id:
            return self
        if self.scope == "team" and self.team_id and not self.dataset_id:
            return self
        if self.scope == "organization" and not self.dataset_id and not self.team_id:
            return self
        raise ValueError("Choose a dataset or team only when sharing with that scope")


class KnowledgeEntry(KnowledgeDraft):
    """An exact, reviewed version and its provenance."""

    id: UUID
    status: KnowledgeStatus
    revision: int
    edit_version: int
    supersedes_id: UUID | None
    source_investigation_id: UUID | None
    source_issue_id: UUID | None
    source_snapshot: dict[str, Any]
    created_by: UUID | None
    reviewed_by: UUID | None
    created_at: datetime
    reviewed_at: datetime | None
    dataset_name: str | None = None
    team_name: str | None = None
    reviewer_name: str | None = None


class KnowledgeReview(BaseModel):
    """Approve the exact proposal, or dismiss it."""

    decision: Literal["approve", "dismiss", "withdraw"]
    expected_edit_version: int = Field(ge=1)


class KnowledgeReviewEvent(BaseModel):
    """An immutable record of exactly what a person reviewed."""

    id: int
    decision: str
    actor_id: UUID | None
    actor_name: str | None
    snapshot: dict[str, Any]
    note: str | None
    created_at: datetime


class KnowledgeUsage(BaseModel):
    """Sources actually supplied to one investigation, including historical versions."""

    sources: list[dict[str, Any]] = Field(default_factory=list)
    retrieval_status: Literal["ready", "disabled", "unavailable"] = "disabled"
