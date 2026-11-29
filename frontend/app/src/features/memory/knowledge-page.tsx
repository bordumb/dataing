import { useDeferredValue, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { ArrowLeft, BookOpen, Loader2, Plus, Search } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { useRole } from "@/lib/auth";
import {
  useKnowledge,
  useKnowledgeEntry,
  useKnowledgeIndexStatus,
  useKnowledgeReviews,
  type KnowledgeEntry,
  type KnowledgeKind,
  type KnowledgeScope,
} from "@/lib/api/knowledge";
import { KnowledgeCard } from "./knowledge-panel";
import { KnowledgeEditor } from "./knowledge-editor";
import { Markdown } from "@/components/markdown";

export function KnowledgePage() {
  const { isMember } = useRole();
  const [params] = useSearchParams();
  const selectedId = params.get("entry");
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState<KnowledgeEntry["status"]>("approved");
  const [offset, setOffset] = useState(0);
  const [adding, setAdding] = useState(false);
  const [scope, setScope] = useState<KnowledgeScope | "">("");
  const [kind, setKind] = useState<KnowledgeKind | "">("");
  const entries = useKnowledge({
    status,
    search: useDeferredValue(search),
    limit: 25,
    offset,
    scope: scope || undefined,
    kind: kind || undefined,
  });
  const selected = useKnowledgeEntry(selectedId);
  const index = useKnowledgeIndexStatus();
  const reviews = useKnowledgeReviews(selectedId);
  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h1 className="flex items-center gap-2 text-2xl font-semibold">
            <BookOpen className="h-6 w-6" />
            Knowledge
          </h1>
          <p className="mt-1 text-sm text-muted-foreground">
            Business rules, lessons, and playbooks your organization can reuse.
          </p>
        </div>
        {isMember && (
          <Button onClick={() => setAdding(true)}>
            <Plus className="mr-2 h-4 w-4" />
            Propose knowledge
          </Button>
        )}
      </div>
      {index.data && (
        <p className="text-xs text-muted-foreground">
          {index.data.semantic_search_enabled
            ? "Reviewed knowledge is available to investigations."
            : "Investigations use reviewed knowledge from the library. Advanced knowledge search is not configured."}
          {index.data.semantic_search_enabled &&
            index.data.pending > 0 &&
            ` ${index.data.pending} change${index.data.pending === 1 ? "" : "s"} waiting for search indexing.`}
          {index.data.semantic_search_enabled &&
            index.data.deferred > 0 &&
            " Some search updates are delayed and will retry automatically."}
        </p>
      )}
      {selectedId ? (
        <div className="space-y-4">
          <Button variant="ghost" size="sm" asChild>
            <Link to="/knowledge">
              <ArrowLeft className="mr-1 h-4 w-4" />
              Back to library
            </Link>
          </Button>
          {selected.isPending ? (
            <Loader2
              className="h-5 w-5 animate-spin"
              aria-label="Loading knowledge"
            />
          ) : selected.isError ? (
            <p className="text-sm text-destructive">
              This knowledge is unavailable or you do not have access.{" "}
              <button
                className="underline"
                onClick={() => void selected.refetch()}
              >
                Retry
              </button>
            </p>
          ) : (
            <>
              <KnowledgeCard entry={selected.data} canWrite={isMember} />
              <section
                className="rounded-lg border p-4"
                aria-label="Review history"
              >
                <h2 className="mb-3 font-semibold">Review history</h2>
                {reviews.isPending ? (
                  <p className="text-sm text-muted-foreground">
                    Loading reviews…
                  </p>
                ) : reviews.isError ? (
                  <p className="text-sm text-destructive">
                    Could not load review history.
                  </p>
                ) : !reviews.data.length ? (
                  <p className="text-sm text-muted-foreground">
                    No reviews yet.
                  </p>
                ) : (
                  reviews.data.map((review) => (
                    <details key={review.id} className="border-t py-3 text-sm">
                      <summary className="cursor-pointer">
                        {review.decision} ·{" "}
                        {review.actor_name ?? "a team member"} ·{" "}
                        {new Date(review.created_at).toLocaleString()}
                      </summary>
                      {typeof review.snapshot.content === "string" && (
                        <div className="mt-3">
                          <Markdown>{review.snapshot.content}</Markdown>
                        </div>
                      )}
                      {review.note && (
                        <p className="mt-2 text-muted-foreground">
                          {review.note}
                        </p>
                      )}
                    </details>
                  ))
                )}
              </section>
            </>
          )}
        </div>
      ) : (
        <>
          <div className="flex flex-wrap items-center gap-3">
            <select
              aria-label="Filter knowledge scope"
              className="h-10 rounded-md border bg-background px-3 text-sm"
              value={scope}
              onChange={(event) => {
                setScope(event.target.value as KnowledgeScope | "");
                setOffset(0);
              }}
            >
              <option value="">All sharing scopes</option>
              <option value="organization">Organization</option>
              <option value="dataset">Dataset</option>
              <option value="team">My teams</option>
            </select>
            <select
              aria-label="Filter knowledge type"
              className="h-10 rounded-md border bg-background px-3 text-sm"
              value={kind}
              onChange={(event) => {
                setKind(event.target.value as KnowledgeKind | "");
                setOffset(0);
              }}
            >
              <option value="">All knowledge types</option>
              <option value="business_rule">Business rules</option>
              <option value="lesson">Lessons learned</option>
              <option value="playbook">Playbooks</option>
            </select>
            <div className="relative min-w-[200px] flex-1">
              <Search className="absolute left-3 top-3 h-4 w-4 text-muted-foreground" />
              <Input
                aria-label="Search knowledge"
                placeholder="Search business rules and lessons"
                className="pl-9"
                maxLength={200}
                value={search}
                onChange={(event) => {
                  setSearch(event.target.value);
                  setOffset(0);
                }}
              />
            </div>
            <select
              aria-label="Knowledge review status"
              className="h-10 rounded-md border bg-background px-3 text-sm"
              value={status}
              onChange={(event) => {
                setStatus(event.target.value as KnowledgeEntry["status"]);
                setOffset(0);
              }}
            >
              <option value="approved">Approved knowledge</option>
              <option value="proposed">Awaiting review</option>
              <option value="dismissed">Dismissed proposals</option>
              <option value="superseded">Previous versions</option>
              <option value="withdrawn">Withdrawn knowledge</option>
            </select>
          </div>
          <div className="space-y-4" aria-live="polite">
            {entries.isPending ? (
              <Loader2
                className="h-5 w-5 animate-spin"
                aria-label="Loading knowledge"
              />
            ) : entries.isError ? (
              <p className="text-sm text-destructive">
                Could not load knowledge.{" "}
                <button
                  className="underline"
                  onClick={() => void entries.refetch()}
                >
                  Retry
                </button>
              </p>
            ) : !entries.data.length ? (
              <div className="rounded-lg border border-dashed p-10 text-center text-muted-foreground">
                <BookOpen className="mx-auto mb-3 h-8 w-8" />
                <p>
                  No{" "}
                  {status === "proposed"
                    ? "proposals awaiting review"
                    : "knowledge found"}
                  .
                </p>
                <p className="mt-1 text-sm">
                  Confirm an investigation to propose a lesson, or document a
                  business rule here.
                </p>
              </div>
            ) : (
              entries.data.map((entry) => (
                <KnowledgeCard
                  key={entry.id}
                  entry={entry}
                  canWrite={isMember}
                />
              ))
            )}
          </div>
          {(offset > 0 || entries.data?.length === 25) && (
            <div className="flex justify-end gap-2">
              <Button
                variant="outline"
                disabled={!offset}
                onClick={() => setOffset(Math.max(0, offset - 25))}
              >
                Previous
              </Button>
              <Button
                variant="outline"
                disabled={entries.data?.length !== 25}
                onClick={() => setOffset(offset + 25)}
              >
                Next
              </Button>
            </div>
          )}
        </>
      )}
      {adding && <KnowledgeEditor onClose={() => setAdding(false)} />}
    </div>
  );
}
