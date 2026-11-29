import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useJwtAuth } from "@/lib/auth/jwt-context";
import customInstance from "./client";
import type {
  KnowledgeDataset,
  KnowledgeDraft,
  KnowledgeEntry,
  KnowledgeIndexStatus,
  KnowledgeReview,
  KnowledgeReviewEvent,
  KnowledgeTeam,
} from "./model";

export type { KnowledgeDraft, KnowledgeEntry } from "./model";
export type KnowledgeKind = NonNullable<KnowledgeDraft["kind"]>;
export type KnowledgeScope = NonNullable<KnowledgeDraft["scope"]>;

/** The exact bounded version supplied to a model, not a live edited record. */
export interface KnowledgeSource {
  id: string;
  revision: number;
  kind: KnowledgeKind;
  title: string;
  content: string;
  scope: KnowledgeScope;
  dataset_id: string | null;
  team_id: string | null;
  source_issue_id: string | null;
  reviewed_at: string | null;
}

export interface KnowledgeUsage {
  sources: KnowledgeSource[];
  retrieval_status: "ready" | "disabled" | "unavailable";
}

export interface KnowledgeFilters {
  status?: KnowledgeEntry["status"];
  dataset_id?: string;
  investigation_id?: string;
  search?: string;
  limit?: number;
  offset?: number;
  scope?: KnowledgeScope;
  kind?: KnowledgeKind;
}

function useIdentity() {
  const { org, user } = useJwtAuth();
  return [org?.id, user?.id];
}

export function useKnowledge(filters: KnowledgeFilters) {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "list", filters],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeEntry[]>({
        url: "/api/v1/knowledge",
        method: "GET",
        params: { ...filters },
        signal,
      }),
  });
}

export function useKnowledgeEntry(id: string | null) {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "entry", id],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeEntry>({
        url: `/api/v1/knowledge/${id}`,
        method: "GET",
        signal,
      }),
    enabled: !!id,
  });
}

export function useKnowledgeUsage(
  investigationId: string | null,
  running = false,
) {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "used", investigationId],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeUsage>({
        url: `/api/v1/knowledge/investigations/${investigationId}/used`,
        method: "GET",
        signal,
      }),
    enabled: !!investigationId,
    refetchInterval: running ? 10000 : false,
  });
}

export function useKnowledgeReviews(id: string | null) {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "reviews", id],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeReviewEvent[]>({
        url: `/api/v1/knowledge/${id}/reviews`,
        method: "GET",
        signal,
      }),
    enabled: !!id,
  });
}

export function useKnowledgeTeams() {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "teams"],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeTeam[]>({
        url: "/api/v1/knowledge/teams",
        method: "GET",
        signal,
      }),
  });
}

export function useKnowledgeDatasets(search: string) {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "datasets", search],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeDataset[]>({
        url: "/api/v1/knowledge/datasets",
        method: "GET",
        params: { search },
        signal,
      }),
  });
}

export function useKnowledgeIndexStatus() {
  const identity = useIdentity();
  return useQuery({
    queryKey: ["knowledge", ...identity, "index-status"],
    queryFn: ({ signal }) =>
      customInstance<KnowledgeIndexStatus>({
        url: "/api/v1/knowledge/status",
        method: "GET",
        signal,
      }),
    refetchInterval: 30000,
  });
}

type KnowledgeChange =
  | { action: "propose"; draft: KnowledgeDraft }
  | { action: "correct"; entry: KnowledgeEntry; draft: KnowledgeDraft }
  | { action: "edit"; entry: KnowledgeEntry; draft: KnowledgeDraft }
  | {
      action: "review";
      entry: KnowledgeEntry;
      decision: KnowledgeReview["decision"];
    };

export function useChangeKnowledge() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: (change: KnowledgeChange) => {
      if (change.action === "propose") {
        return customInstance<KnowledgeEntry>({
          url: "/api/v1/knowledge",
          method: "POST",
          data: change.draft,
        });
      }
      const url = `/api/v1/knowledge/${change.entry.id}`;
      if (change.action === "review") {
        return customInstance<KnowledgeEntry>({
          url: `${url}/review`,
          method: "POST",
          data: {
            decision: change.decision,
            expected_edit_version: change.entry.edit_version,
          } satisfies KnowledgeReview,
        });
      }
      return customInstance<KnowledgeEntry>({
        url: change.action === "correct" ? `${url}/corrections` : url,
        method: change.action === "correct" ? "POST" : "PATCH",
        params:
          change.action === "edit"
            ? { expected_edit_version: change.entry.edit_version }
            : undefined,
        data: change.draft,
      });
    },
    onSuccess: () => void client.invalidateQueries({ queryKey: ["knowledge"] }),
    // Reload stale proposal versions after a concurrent edit/review, too.
    onError: () => void client.invalidateQueries({ queryKey: ["knowledge"] }),
  });
}
