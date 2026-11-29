import { useState } from "react";
import { Link } from "react-router-dom";
import { BookOpen, CheckCircle2, Loader2, Plus } from "lucide-react";
import { toast } from "sonner";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { Markdown } from "@/components/markdown";
import { useRole } from "@/lib/auth";
import {
  useChangeKnowledge,
  useKnowledge,
  useKnowledgeUsage,
  type KnowledgeEntry,
  type KnowledgeKind,
  type KnowledgeSource,
} from "@/lib/api/knowledge";
import { errorText } from "@/lib/api/error-message";
import { KnowledgeEditor } from "./knowledge-editor";

const kindLabels: Record<KnowledgeKind, string> = {
  business_rule: "Business rule",
  lesson: "Lesson learned",
  playbook: "Playbook",
};

export function KnowledgeCard({
  entry,
  canWrite,
}: {
  entry: KnowledgeEntry;
  canWrite: boolean;
}) {
  const [editing, setEditing] = useState(false);
  const [correcting, setCorrecting] = useState(false);
  const [withdrawing, setWithdrawing] = useState(false);
  const change = useChangeKnowledge();
  const decide = async (decision: "dismiss" | "withdraw") => {
    try {
      await change.mutateAsync({ action: "review", entry, decision });
      setWithdrawing(false);
      toast.success(
        decision === "dismiss" ? "Proposal dismissed" : "Knowledge withdrawn",
      );
    } catch (error) {
      toast.error("Could not update knowledge", {
        description: errorText(error),
      });
    }
  };
  const scope =
    entry.scope === "dataset"
      ? (entry.dataset_name ?? "Dataset")
      : entry.scope === "team"
        ? (entry.team_name ?? "Team")
        : "Organization";
  return (
    <article
      id={`knowledge-${entry.id}`}
      className="rounded-lg border bg-card p-4"
    >
      <div className="mb-2 flex flex-wrap items-center gap-2">
        <Badge variant="outline">{kindLabels[entry.kind ?? "lesson"]}</Badge>
        <Badge variant={entry.status === "approved" ? "success" : "secondary"}>
          {entry.status === "proposed" ? "Awaiting review" : entry.status}
        </Badge>
        <span className="text-xs text-muted-foreground">
          {scope} · v{entry.revision}
        </span>
      </div>
      <h3 className="font-semibold">
        <Link to={`/knowledge?entry=${entry.id}`} className="hover:underline">
          {entry.title}
        </Link>
      </h3>
      <div className="mt-2 text-sm">
        <Markdown>{entry.content}</Markdown>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-3 text-xs text-muted-foreground">
        {entry.reviewed_at && (
          <span>
            Reviewed by {entry.reviewer_name ?? "an authorized reviewer"} ·{" "}
            {new Date(entry.reviewed_at).toLocaleDateString()}
          </span>
        )}
        {!entry.reviewed_at && (
          <span>
            Proposed {new Date(entry.created_at).toLocaleDateString()}
          </span>
        )}
        {entry.source_issue_id && (
          <Link
            className="text-primary hover:underline"
            to={`/issues/${entry.source_issue_id}`}
          >
            Source investigation
          </Link>
        )}
        {entry.dataset_id && entry.dataset_name && (
          <Link
            className="text-primary hover:underline"
            to={`/datasets/${entry.dataset_id}`}
          >
            Dataset
          </Link>
        )}
        {entry.supersedes_id && (
          <Link
            className="text-primary hover:underline"
            to={`/knowledge?entry=${entry.supersedes_id}`}
          >
            Previous version
          </Link>
        )}
      </div>
      {canWrite && (
        <div className="mt-3 flex flex-wrap gap-2">
          {entry.status === "proposed" && (
            <>
              <Button size="sm" onClick={() => setEditing(true)}>
                <CheckCircle2 className="mr-1 h-3.5 w-3.5" />
                Review proposal
              </Button>
              <Button
                size="sm"
                variant="ghost"
                disabled={change.isPending}
                onClick={() => void decide("dismiss")}
              >
                Dismiss
              </Button>
            </>
          )}
          {entry.status === "approved" && (
            <>
              <Button
                size="sm"
                variant="outline"
                onClick={() => setCorrecting(true)}
              >
                Propose correction
              </Button>
              <Button
                size="sm"
                variant="ghost"
                onClick={() => setWithdrawing(true)}
              >
                Withdraw
              </Button>
            </>
          )}
        </div>
      )}
      {withdrawing && (
        <div className="mt-3 rounded-md bg-muted p-3 text-sm">
          <p>
            Withdraw this version from future investigations? Its review history
            will remain available.
          </p>
          <div className="mt-2 flex gap-2">
            <Button
              size="sm"
              variant="destructive"
              disabled={change.isPending}
              onClick={() => void decide("withdraw")}
            >
              Withdraw knowledge
            </Button>
            <Button
              size="sm"
              variant="ghost"
              onClick={() => setWithdrawing(false)}
            >
              Cancel
            </Button>
          </div>
        </div>
      )}
      {(editing || correcting) && (
        <KnowledgeEditor
          key={entry.id}
          entry={entry}
          correction={correcting}
          onClose={() => {
            setEditing(false);
            setCorrecting(false);
          }}
        />
      )}
    </article>
  );
}

/** Can also render immutable sources from an issue chat reply's payload. */
export function KnowledgeSources({ sources }: { sources: KnowledgeSource[] }) {
  if (!sources.length) return null;
  return (
    <details className="mt-3 rounded-md border bg-muted/30 p-3 text-xs">
      <summary className="cursor-pointer font-medium">
        Knowledge supplied · {sources.length} reference
        {sources.length === 1 ? "" : "s"}
      </summary>
      <p className="mt-2 text-muted-foreground">
        Reviewed references suggested checks; current findings still require
        evidence.
      </p>
      <ul className="mt-2 space-y-3">
        {sources.map((source) => (
          <li key={source.id}>
            <Link
              className="font-medium text-primary hover:underline"
              to={`/knowledge?entry=${source.id}`}
            >
              {source.title}
            </Link>
            <span className="ml-2 text-muted-foreground">
              v{source.revision} · {source.scope}
            </span>
            <p className="mt-1 whitespace-pre-wrap text-muted-foreground">
              {source.content}
            </p>
          </li>
        ))}
      </ul>
    </details>
  );
}

export function InvestigationKnowledge({
  investigationId,
  confirmed,
  canWrite,
}: {
  investigationId: string;
  confirmed: boolean;
  canWrite: boolean;
}) {
  const usage = useKnowledgeUsage(investigationId);
  const lessons = useKnowledge({ investigation_id: investigationId });
  const current =
    lessons.data?.filter(
      (entry) => entry.status === "proposed" || entry.status === "approved",
    ) ?? [];
  return (
    <div className="mt-4 space-y-3 border-t pt-3">
      {usage.data && <KnowledgeSources sources={usage.data.sources} />}
      {usage.isError && (
        <p className="text-xs text-destructive">
          Could not load knowledge references.{" "}
          <button className="underline" onClick={() => void usage.refetch()}>
            Retry
          </button>
        </p>
      )}
      {usage.data?.retrieval_status === "unavailable" && (
        <p className="text-xs text-muted-foreground">
          Knowledge search was unavailable. Reviewed references, when listed,
          came from the knowledge library.
        </p>
      )}
      {confirmed && (
        <>
          <h4 className="flex items-center gap-1.5 text-sm font-semibold">
            <BookOpen className="h-4 w-4" />
            Lesson from this investigation
          </h4>
          {lessons.isPending && (
            <p className="text-xs text-muted-foreground">
              Loading the proposed lesson…
            </p>
          )}
          {lessons.isError && (
            <p className="text-xs text-destructive">
              Could not load the lesson.{" "}
              <button
                className="underline"
                onClick={() => void lessons.refetch()}
              >
                Retry
              </button>
            </p>
          )}
          {!lessons.isPending && !lessons.isError && !current.length && (
            <p className="text-xs text-muted-foreground">
              No lesson is awaiting review. Private scratch conversations are
              not shared automatically.
            </p>
          )}
          {current.map((entry) => (
            <KnowledgeCard key={entry.id} entry={entry} canWrite={canWrite} />
          ))}
        </>
      )}
    </div>
  );
}

export function DatasetKnowledgePanel({ datasetId }: { datasetId: string }) {
  const { isMember } = useRole();
  const [status, setStatus] = useState<"approved" | "proposed">("approved");
  const [adding, setAdding] = useState(false);
  const [offset, setOffset] = useState(0);
  const entries = useKnowledge({
    dataset_id: datasetId,
    status,
    limit: 20,
    offset,
  });
  return (
    <section className="space-y-4" aria-label="Reviewed dataset knowledge">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h3 className="font-semibold">Rules and learned lessons</h3>
          <p className="text-sm text-muted-foreground">
            Approved knowledge guides future investigations of this dataset.
          </p>
        </div>
        {isMember && (
          <Button variant="outline" size="sm" onClick={() => setAdding(true)}>
            <Plus className="mr-1 h-4 w-4" />
            Propose knowledge
          </Button>
        )}
      </div>
      <div className="flex gap-2">
        {(["approved", "proposed"] as const).map((value) => (
          <Button
            key={value}
            size="sm"
            variant={status === value ? "secondary" : "ghost"}
            aria-pressed={status === value}
            onClick={() => {
              setStatus(value);
              setOffset(0);
            }}
          >
            {value === "approved" ? "Approved" : "Awaiting review"}
          </Button>
        ))}
      </div>
      {entries.isPending ? (
        <Loader2
          className="h-5 w-5 animate-spin"
          aria-label="Loading knowledge"
        />
      ) : entries.isError ? (
        <p className="text-sm text-destructive">
          Could not load knowledge.{" "}
          <button className="underline" onClick={() => void entries.refetch()}>
            Retry
          </button>
        </p>
      ) : !entries.data.length ? (
        <p className="rounded-lg border border-dashed p-6 text-center text-sm text-muted-foreground">
          {status === "approved"
            ? "No approved knowledge yet. Propose a business rule or confirm an investigation to capture a lesson."
            : "No proposals awaiting review."}
        </p>
      ) : (
        entries.data.map((entry) => (
          <KnowledgeCard key={entry.id} entry={entry} canWrite={isMember} />
        ))
      )}
      {(offset > 0 || entries.data?.length === 20) && (
        <div className="flex justify-end gap-2">
          <Button
            variant="ghost"
            size="sm"
            disabled={offset === 0}
            onClick={() => setOffset(Math.max(0, offset - 20))}
          >
            Previous
          </Button>
          <Button
            variant="ghost"
            size="sm"
            disabled={entries.data?.length !== 20}
            onClick={() => setOffset(offset + 20)}
          >
            Next
          </Button>
        </div>
      )}
      {adding && (
        <KnowledgeEditor
          datasetId={datasetId}
          onClose={() => setAdding(false)}
        />
      )}
    </section>
  );
}
