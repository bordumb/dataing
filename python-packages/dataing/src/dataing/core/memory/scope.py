"""Stable isolation boundaries; hierarchy is composed by Dataing, not Hindsight."""

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class MemoryScope:
    """An isolated tenant, dataset, or team search bank."""

    tenant_id: UUID
    kind: str
    resource_id: UUID | None = None

    @property
    def bank_id(self) -> str:
        """Return a deterministic provider id derived only from trusted identity."""
        suffix = f"-{self.resource_id.hex}" if self.resource_id else ""
        return f"dataing-{self.tenant_id.hex}-{self.kind}{suffix}"

    @property
    def tags(self) -> list[str]:
        """Return stable consolidation tags, without investigation/session ids."""
        return [f"scope:{self.kind}:{self.resource_id or self.tenant_id}"]


def document_id(entry_id: UUID | str) -> str:
    """Give every immutable reviewed version a stable, retry-safe document id."""
    return f"knowledge-{entry_id}"
