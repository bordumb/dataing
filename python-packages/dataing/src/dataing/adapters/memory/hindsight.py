"""Hindsight REST adapter using the existing HTTP dependency."""

from typing import Any
from urllib.parse import quote

import httpx

from dataing.adapters.memory.bank_templates import BANK_PROFILE
from dataing.core.memory.scope import MemoryScope, document_id
from dataing.core.memory.types import KnowledgeEntry


class HindsightMemoryIndex:
    """Transport only; canonical approval and access stay in Dataing."""

    def __init__(self, url: str, api_key: str = "") -> None:
        """Bind a backend-only endpoint and optional cloud bearer token."""
        self.url = url.rstrip("/")
        self.headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    def _bank(self, scope: MemoryScope) -> str:
        return f"{self.url}/v1/default/banks/{quote(scope.bank_id, safe='')}"

    async def retain(self, scope: MemoryScope, entry: KnowledgeEntry) -> None:
        """Provision a bank and synchronously index only the reviewed text."""
        async with httpx.AsyncClient(headers=self.headers, timeout=180) as client:
            response = await client.put(self._bank(scope), json=BANK_PROFILE)
            response.raise_for_status()
            # Models consolidate inside one permission boundary. They are derived
            # drafts, never approved business logic or direct runtime instructions.
            model_id = "known-failure-modes" if scope.kind == "dataset" else "shared-playbooks"
            model = await client.get(f"{self._bank(scope)}/mental-models/{model_id}")
            if model.status_code == 404:
                model = await client.post(
                    f"{self._bank(scope)}/mental-models",
                    json={
                        "id": model_id,
                        "name": model_id.replace("-", " ").title(),
                        "source_query": (
                            "Summarize business definitions, known failure mechanisms, and "
                            "diagnostic checks in this scope. Cite sources and preserve "
                            "conditions and conflicting findings. Never assume a remedy worked."
                        ),
                        "tags": scope.tags,
                        "max_tokens": 1200,
                        "trigger": {"refresh_after_consolidation": True},
                    },
                )
                if model.status_code != 409:
                    model.raise_for_status()
            else:
                model.raise_for_status()
            response = await client.post(
                f"{self._bank(scope)}/memories",
                json={
                    "async": False,
                    "items": [
                        {
                            "content": f"{entry.title}\n\n{entry.content}",
                            "context": f"Reviewed {entry.kind}; applies to {entry.scope} only",
                            "document_id": document_id(entry.id),
                            "update_mode": "replace",
                            "timestamp": entry.reviewed_at.isoformat()
                            if entry.reviewed_at
                            else None,
                            "metadata": {
                                "knowledge_id": str(entry.id),
                                "revision": str(entry.revision),
                                "source_investigation_id": str(entry.source_investigation_id or ""),
                            },
                            "tags": [*scope.tags, f"kind:{entry.kind}"],
                            "observation_scopes": [scope.tags],
                        }
                    ],
                },
            )
            response.raise_for_status()

    async def delete(self, scope: MemoryScope, entry: KnowledgeEntry) -> None:
        """Delete this exact version; an absent bank/document is already deleted."""
        async with httpx.AsyncClient(headers=self.headers, timeout=30) as client:
            response = await client.delete(
                f"{self._bank(scope)}/documents/{quote(document_id(entry.id), safe='')}"
            )
            if response.status_code != 404:
                response.raise_for_status()

    async def recall(self, scope: MemoryScope, query: str) -> list[dict[str, Any]]:
        """Recall attributable facts only, with strict tags and a bounded timeout."""
        async with httpx.AsyncClient(headers=self.headers, timeout=5) as client:
            response = await client.post(
                f"{self._bank(scope)}/memories/recall",
                json={
                    "query": query[:2000],
                    "types": ["world", "experience"],
                    "tags": scope.tags,
                    "tags_match": "all_strict",
                    "budget": "low",
                    "max_tokens": 1800,
                },
            )
            if response.status_code == 404:
                return []
            response.raise_for_status()
            results = response.json().get("results", [])
            return [item for item in results if isinstance(item, dict)][:30]
