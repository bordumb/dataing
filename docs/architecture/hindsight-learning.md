# Reviewed knowledge and learning

Dataing learns through explicitly reviewed business rules, incident lessons, and playbooks.
Approving knowledge makes it reusable; confirming an investigation alone only proposes a
lesson. It does not certify that a recommended remedy was applied or succeeded.

## Learning loop

1. A finished shared investigation is confirmed. Dataing proposes a reusable conclusion and
   links its source issue/investigation. Query results and private scratch conversations are
   not automatically exported to memory.
2. A writer edits the proposal, chooses dataset, team, or organization scope, then approves
   its exact version. Dataset business rules and playbooks can also be proposed directly.
3. Approval writes a canonical record, immutable review snapshot, and delivery event in one
   application database transaction.
4. A dedicated Temporal workflow drains the delivery outbox. It indexes approved versions
   into Hindsight, creates scoped background summaries, and retries outages with backoff.
5. New investigations retrieve relevant knowledge before generating hypotheses. Hindsight
   ranks facts; Dataing reloads current, approved canonical documents before supplying their
   bounded text. Live SQL and evidence still determine the new conclusion.
6. Corrections remain proposals while the approved version stays available. Approval
   supersedes the old version. Withdrawal or rejecting the source outcome excludes affected
   lessons immediately and queues their deletion. Reconfirming a rejected source proposes
   a new version; withdrawn text is never silently approved again.

## Ownership and hierarchy

```
Dataing application database
  tenant
    knowledge_entries           exact approved/proposed versions
      knowledge_review_events   who reviewed which text and sharing scope
      knowledge_outbox          durable retain/delete events
    investigation_knowledge_usage  exact source snippets supplied to a run

Hindsight database (separate service, separate migrations)
  dataing-{tenant}-organization
  dataing-{tenant}-dataset-{dataset UUID}
  dataing-{tenant}-team-{team UUID}
    document: knowledge-{canonical version UUID}
    extracted facts, observations, and derived mental models
```

Hindsight banks are flat isolation boundaries. Dataing composes the hierarchy explicitly.
Shared investigations search up to five explicitly referenced datasets and the organization.
Issue replies search the issue's dataset and organization.
Private scratch replies can also search the asker's current teams. A team-only lesson never
enters a shared reply implicitly. Publishing a reusable lesson to the organization is an
explicit sharing decision. There is no cross-tenant search.

Stable scope tags govern filtering and observation consolidation. Investigation ids are
provenance metadata, not consolidation scopes. Mental models consolidate known failure
modes for a dataset or shared playbooks for a team/organization. They are derived drafts;
the runtime uses attributable facts to select reviewed canonical text. Auto-refreshed
summary prose is never silently treated as an approved business rule.

## Code map

| Responsibility | Location |
| --- | --- |
| Knowledge contracts, isolation, provider protocol | `python-packages/dataing/src/dataing/core/memory/` |
| Canonical records, review transactions, authorization | `python-packages/dataing/src/dataing/adapters/db/memory_repository.py` |
| Hindsight REST transport and bank missions | `python-packages/dataing/src/dataing/adapters/memory/` |
| Retrieval and canonical validation | `python-packages/dataing/src/dataing/services/memory.py` |
| Recall and durable outbox delivery activities | `python-packages/dataing/src/dataing/temporal/activities/memory.py` |
| Background delivery workflow | `python-packages/dataing/src/dataing/temporal/workflows/memory_learning.py` |
| Review/library APIs | `python-packages/dataing/src/dataing/entrypoints/api/routes/memory.py` |
| Schema | `python-packages/dataing/migrations/041_shared_knowledge.sql` |
| Library, dataset panel, source references, lesson editor | `frontend/app/src/features/memory/` |
| Frontend API wrapper and generated contracts | `frontend/app/src/lib/api/knowledge.ts`, `frontend/app/src/lib/api/model/` |

## Enable semantic memory search

Canonical knowledge and lexical retrieval work without Hindsight. To enable the optional
Compose service, add these settings to the deployment's environment:

```dotenv
HINDSIGHT_URL=http://hindsight:8888
HINDSIGHT_LLM_PROVIDER=anthropic
HINDSIGHT_LLM_API_KEY=<provider key for extraction and summaries>
HINDSIGHT_LLM_MODEL=<supported extraction model>
HINDSIGHT_DB_PASSWORD=<separate database password>
```

Start the regular stack with `docker compose --profile learning up -d --build`. Migration
041 is applied by the existing migration runner. Hindsight manages its own schema in a
separate pgvector PostgreSQL service and volume. Its API and control plane have no host
ports published; application users go through Dataing's permission checked APIs.

For an existing/cloud Hindsight instance, set `HINDSIGHT_URL` and, if required,
`HINDSIGHT_API_KEY` on the Dataing API and worker. Do not put those settings in frontend
variables. The Compose default pins Hindsight 0.10.2; `HINDSIGHT_IMAGE` can override it.
See the [official installation guide](https://hindsight.vectorize.io/developer/installation)
and [release](https://github.com/vectorize-io/hindsight/releases/tag/v0.10.2).

## Operations and limits

For the fixture demo, run `just demo`. It seeds reviewed examples and a proposal, connects
the fixture datasource, and enables local Hindsight using the existing Anthropic key when
available. `DEMO_LEARNING=0` selects canonical/lexical retrieval, and `DEMO_LEARNING=1`
requires a configured provider. An external `HINDSIGHT_URL` takes precedence over local
startup. See [the demo guide](../../demo/README.md#learning-demo).

- The worker starts one durable `dataing-memory-learning` workflow per Temporal namespace.
  If multiple independent Dataing databases share a namespace, use separate namespaces.
- Every immutable version has a stable document id. Retries replace that document instead
  of accumulating duplicate lessons. Retain is synchronous; an event is marked delivered
  only after Hindsight acknowledges indexing. Deletion accepts an already absent document.
- Delivery claims use database row locks and bounded batches. Failures persist the attempt
  count and next retry time; outages never fail an investigation. The library reports pending
  and delayed updates. Provider response bodies and credentials are not logged.
- Recall has a five-second HTTP timeout, at most ten bank queries, and a maximum of eight
  canonical snippets of 1,800 characters each. Dataset business rules are always eligible.
  Each bank request has a six-second wall-clock deadline. Chat recall stops after twelve
  seconds and investigation recall after twenty seconds.
  Lexical search provides a fallback when semantic search is disabled or unavailable.
- Corrections, membership changes, and refutations are checked against Dataing after search.
  Historical investigation source snapshots remain visible as the versions actually supplied.
  Withdrawing a source does not rewrite a completed investigation's history.
- Deleting a dataset or team withdraws its active knowledge transactionally and queues
  deletion from search. Stable scope ids remain as tombstones for delivery and review history.
- Rebuild a lost index or replay failed changes for a tenant with
  `uv run python python-packages/dataing/scripts/reindex_memory.py <tenant UUID>`.
  This queues current approvals and removal of non-approved versions. The worker delivers
  them using the same retry path. It does not delete any application records.
- Runtime retrieval covers dataset/organization knowledge and private team references.
  Learning records are curated knowledge, not model fine-tuning. Success rates, conflicts,
  and summary quality still need evaluation before automatically promoting any learned rule.
