-- Dataing owns reviewed versions; Hindsight is a rebuildable search projection.
CREATE TABLE knowledge_entries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    kind TEXT NOT NULL CHECK (kind IN ('business_rule', 'lesson', 'playbook')),
    title TEXT NOT NULL CHECK (length(trim(title)) BETWEEN 1 AND 200),
    content TEXT NOT NULL CHECK (length(trim(content)) BETWEEN 1 AND 12000),
    scope TEXT NOT NULL CHECK (scope IN ('dataset', 'team', 'organization')),
    -- Stable scope tombstones survive resource deletion so its search documents
    -- can be removed and historical review evidence can be preserved.
    dataset_id UUID,
    team_id UUID,
    status TEXT NOT NULL DEFAULT 'proposed'
        CHECK (status IN ('proposed', 'approved', 'dismissed', 'superseded', 'withdrawn')),
    revision INT NOT NULL DEFAULT 1 CHECK (revision > 0),
    edit_version INT NOT NULL DEFAULT 1 CHECK (edit_version > 0),
    supersedes_id UUID REFERENCES knowledge_entries(id),
    source_investigation_id UUID REFERENCES investigations(id) ON DELETE SET NULL,
    source_issue_id UUID REFERENCES issues(id) ON DELETE SET NULL,
    source_snapshot JSONB NOT NULL DEFAULT '{}',
    created_by UUID REFERENCES users(id) ON DELETE SET NULL,
    reviewed_by UUID REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    reviewed_at TIMESTAMPTZ,
    CHECK ((scope = 'dataset' AND dataset_id IS NOT NULL AND team_id IS NULL)
        OR (scope = 'team' AND team_id IS NOT NULL AND dataset_id IS NULL)
        OR (scope = 'organization' AND dataset_id IS NULL AND team_id IS NULL))
);
CREATE INDEX knowledge_entries_scope ON knowledge_entries(tenant_id, status, scope);
CREATE INDEX knowledge_entries_dataset ON knowledge_entries(tenant_id, dataset_id);
CREATE INDEX knowledge_entries_team ON knowledge_entries(tenant_id, team_id);
CREATE INDEX knowledge_entries_source ON knowledge_entries(tenant_id, source_investigation_id);
CREATE UNIQUE INDEX knowledge_pending_correction ON knowledge_entries(supersedes_id)
    WHERE supersedes_id IS NOT NULL AND status = 'proposed';
CREATE UNIQUE INDEX knowledge_outcome_proposal ON knowledge_entries(source_investigation_id)
    WHERE source_investigation_id IS NOT NULL AND supersedes_id IS NULL AND kind = 'lesson';

CREATE TABLE knowledge_review_events (
    id BIGSERIAL PRIMARY KEY,
    entry_id UUID NOT NULL REFERENCES knowledge_entries(id) ON DELETE CASCADE,
    decision TEXT NOT NULL,
    actor_id UUID REFERENCES users(id) ON DELETE SET NULL,
    snapshot JSONB NOT NULL,
    note TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX knowledge_review_events_entry ON knowledge_review_events(entry_id, id);

CREATE TABLE knowledge_outbox (
    id BIGSERIAL PRIMARY KEY,
    entry_id UUID NOT NULL REFERENCES knowledge_entries(id) ON DELETE CASCADE,
    operation TEXT NOT NULL CHECK (operation IN ('retain', 'delete')),
    attempts INT NOT NULL DEFAULT 0,
    available_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    delivered_at TIMESTAMPTZ,
    last_error TEXT,
    UNIQUE(entry_id, operation)
);
CREATE INDEX knowledge_outbox_pending ON knowledge_outbox(available_at, id)
    WHERE delivered_at IS NULL;

-- Resource deletion must neither block existing deletion flows nor leave active
-- knowledge behind. Keep scope ids for idempotent deletion from the same bank.
CREATE FUNCTION withdraw_deleted_resource_knowledge() RETURNS TRIGGER AS $$
DECLARE
    entry knowledge_entries%ROWTYPE;
    deleted_scope TEXT;
BEGIN
    deleted_scope := CASE WHEN TG_TABLE_NAME = 'datasets' THEN 'dataset' ELSE 'team' END;
    FOR entry IN
        UPDATE knowledge_entries SET status='withdrawn', reviewed_by=NULL, reviewed_at=NOW()
        WHERE scope=deleted_scope AND status IN ('approved','proposed','superseded')
          AND ((deleted_scope='dataset' AND dataset_id=OLD.id)
            OR (deleted_scope='team' AND team_id=OLD.id))
        RETURNING *
    LOOP
        INSERT INTO knowledge_review_events(entry_id,decision,snapshot,note)
        VALUES (entry.id,'withdrawn',jsonb_build_object(
            'title',entry.title,'content',entry.content,'kind',entry.kind,'scope',entry.scope,
            'dataset_id',entry.dataset_id,'team_id',entry.team_id,
            'revision',entry.revision,'edit_version',entry.edit_version),
            'The sharing resource was deleted');
        IF NOT EXISTS (SELECT 1 FROM knowledge_outbox
            WHERE entry_id=entry.id AND operation='delete') THEN
            INSERT INTO knowledge_outbox(entry_id,operation) VALUES (entry.id,'delete')
            ON CONFLICT(entry_id,operation) DO NOTHING;
        END IF;
    END LOOP;
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;
CREATE TRIGGER withdraw_dataset_knowledge BEFORE DELETE ON datasets
    FOR EACH ROW EXECUTE FUNCTION withdraw_deleted_resource_knowledge();
CREATE TRIGGER withdraw_team_knowledge BEFORE DELETE ON teams
    FOR EACH ROW EXECUTE FUNCTION withdraw_deleted_resource_knowledge();

-- Immutable, bounded copies of the exact approved versions supplied to a run.
CREATE TABLE investigation_knowledge_usage (
    investigation_id UUID PRIMARY KEY REFERENCES investigations(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    sources JSONB NOT NULL,
    retrieval_status TEXT NOT NULL CHECK (retrieval_status IN ('ready', 'disabled', 'unavailable')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
