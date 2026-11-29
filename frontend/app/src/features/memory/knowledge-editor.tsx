import { useDeferredValue, useEffect, useId, useRef, useState } from "react";
import { Loader2 } from "lucide-react";
import { toast } from "sonner";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Textarea } from "@/components/ui/textarea";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import {
  useChangeKnowledge,
  useKnowledgeDatasets,
  useKnowledgeTeams,
  type KnowledgeDraft,
  type KnowledgeEntry,
  type KnowledgeKind,
  type KnowledgeScope,
} from "@/lib/api/knowledge";
import { errorText } from "@/lib/api/error-message";
import { useJwtAuth } from "@/lib/auth/jwt-context";

const selectClass =
  "h-10 w-full rounded-md border border-input bg-background px-3 text-sm";

interface EditorProps {
  entry?: KnowledgeEntry;
  datasetId?: string;
  correction?: boolean;
  onClose: () => void;
}

/** Every sharing decision is visible before saving or approving an exact version. */
export function KnowledgeEditor({
  entry,
  datasetId,
  correction = false,
  onClose,
}: EditorProps) {
  const { org, user } = useJwtAuth();
  const identity = `${org?.id}:${user?.id}`;
  const originalIdentity = useRef(identity);
  useEffect(() => {
    if (identity !== originalIdentity.current) onClose();
  }, [identity, onClose]);
  const id = useId();
  const [title, setTitle] = useState(entry?.title ?? "");
  const [content, setContent] = useState(entry?.content ?? "");
  const [kind, setKind] = useState<KnowledgeKind>(
    entry?.kind ?? (datasetId ? "business_rule" : "lesson"),
  );
  const [scope, setScope] = useState<KnowledgeScope>(
    entry?.scope ?? (datasetId ? "dataset" : "organization"),
  );
  const [selectedDataset, setSelectedDataset] = useState(
    entry?.dataset_id ?? datasetId ?? "",
  );
  const [teamId, setTeamId] = useState(entry?.team_id ?? "");
  const [datasetSearch, setDatasetSearch] = useState("");
  const [currentEntry, setCurrentEntry] = useState(entry);
  const [error, setError] = useState<string | null>(null);
  const datasets = useKnowledgeDatasets(useDeferredValue(datasetSearch));
  const teams = useKnowledgeTeams();
  const change = useChangeKnowledge();
  const valid =
    title.trim().length > 0 &&
    content.trim().length > 0 &&
    (scope !== "dataset" || !!selectedDataset) &&
    (scope !== "team" || !!teamId);
  const teamRestricted = entry?.scope === "team";

  const save = async (approve: boolean) => {
    if (!valid || change.isPending || identity !== originalIdentity.current)
      return;
    setError(null);
    const draft: KnowledgeDraft = {
      title: title.trim(),
      content: content.trim(),
      kind,
      scope,
      dataset_id: scope === "dataset" ? selectedDataset : null,
      team_id: scope === "team" ? teamId : null,
    };
    try {
      let saved: KnowledgeEntry;
      if (currentEntry && !correction) {
        saved = await change.mutateAsync({
          action: "edit",
          entry: currentEntry,
          draft,
        });
      } else if (entry && correction) {
        saved = await change.mutateAsync({ action: "correct", entry, draft });
      } else {
        saved = await change.mutateAsync({ action: "propose", draft });
      }
      setCurrentEntry(saved);
      if (approve) {
        await change.mutateAsync({
          action: "review",
          entry: saved,
          decision: "approve",
        });
      }
      toast.success(approve ? "Knowledge approved" : "Proposal saved", {
        description: approve
          ? "Future investigations can use this reviewed version."
          : "Review the proposal before it becomes available to investigations.",
      });
      onClose();
    } catch (e) {
      setError(errorText(e));
    }
  };

  return (
    <Dialog
      open
      onOpenChange={(open) => {
        if (!open && !change.isPending) onClose();
      }}
    >
      <DialogContent className="max-h-[90vh] max-w-2xl overflow-y-auto">
        <DialogHeader>
          <DialogTitle>
            {correction
              ? "Propose a correction"
              : entry
                ? "Review knowledge"
                : "Propose knowledge"}
          </DialogTitle>
          <DialogDescription>
            {correction
              ? "The approved version stays active until this correction is reviewed."
              : "Capture what others can reuse, including when it applies and how to check it."}
          </DialogDescription>
        </DialogHeader>
        <form
          className="space-y-4"
          onSubmit={(event) => {
            event.preventDefault();
            void save(false);
          }}
        >
          <div className="grid gap-4 sm:grid-cols-2">
            <div className="space-y-1.5">
              <label htmlFor={`${id}-title`} className="text-sm font-medium">
                Title
              </label>
              <Input
                id={`${id}-title`}
                value={title}
                maxLength={200}
                required
                onChange={(e) => setTitle(e.target.value)}
                placeholder="A clear, reusable finding"
              />
            </div>
            <div className="space-y-1.5">
              <label htmlFor={`${id}-kind`} className="text-sm font-medium">
                Type
              </label>
              <select
                id={`${id}-kind`}
                className={selectClass}
                value={kind}
                onChange={(e) => setKind(e.target.value as KnowledgeKind)}
              >
                <option value="business_rule">Business rule</option>
                <option value="lesson">Lesson learned</option>
                <option value="playbook">Playbook</option>
              </select>
            </div>
          </div>
          <div className="space-y-1.5">
            <label htmlFor={`${id}-content`} className="text-sm font-medium">
              What should the system remember?
            </label>
            <Textarea
              id={`${id}-content`}
              rows={9}
              value={content}
              maxLength={12000}
              required
              onChange={(e) => setContent(e.target.value)}
              placeholder="Describe the rule or mechanism, its exceptions, and useful checks. Markdown is supported."
            />
          </div>
          <div className="space-y-1.5">
            <label htmlFor={`${id}-scope`} className="text-sm font-medium">
              Share with
            </label>
            <select
              id={`${id}-scope`}
              value={scope}
              className={selectClass}
              disabled={teamRestricted}
              onChange={(e) => setScope(e.target.value as KnowledgeScope)}
            >
              <option value="dataset">This dataset</option>
              <option value="team" disabled={!teams.data?.length}>
                My team
              </option>
              <option value="organization">Entire organization</option>
            </select>
            <p className="text-xs text-muted-foreground">
              {scope === "organization"
                ? "Anyone in your organization can use this knowledge across teams."
                : scope === "team"
                  ? "Visible to this team's members. Shared issue replies use broader lessons."
                  : "Used when investigating this dataset. Other datasets keep their own rules."}
            </p>
          </div>
          {scope === "dataset" && (
            <div className="space-y-1.5">
              <label
                htmlFor={`${id}-dataset-search`}
                className="text-sm font-medium"
              >
                Dataset
              </label>
              <Input
                id={`${id}-dataset-search`}
                value={datasetSearch}
                maxLength={200}
                onChange={(e) => setDatasetSearch(e.target.value)}
                placeholder="Search datasets by name"
              />
              <select
                aria-label="Choose dataset"
                className={selectClass}
                value={selectedDataset}
                onChange={(e) => setSelectedDataset(e.target.value)}
                required
              >
                <option value="">Choose a dataset</option>
                {selectedDataset &&
                  !datasets.data?.some((d) => d.id === selectedDataset) && (
                    <option value={selectedDataset}>
                      {entry?.dataset_name ?? "Current dataset"}
                    </option>
                  )}
                {datasets.data?.map((d) => (
                  <option key={d.id} value={d.id}>
                    {d.datasource_name} · {d.native_path}
                  </option>
                ))}
              </select>
              {datasets.isError && (
                <p className="text-xs text-destructive">
                  Could not load dataset choices. Try again.
                </p>
              )}
            </div>
          )}
          {scope === "team" && (
            <div className="space-y-1.5">
              <label htmlFor={`${id}-team`} className="text-sm font-medium">
                Team
              </label>
              <select
                id={`${id}-team`}
                className={selectClass}
                value={teamId}
                disabled={teamRestricted}
                onChange={(e) => setTeamId(e.target.value)}
                required
              >
                <option value="">Choose your team</option>
                {teams.data?.map((team) => (
                  <option key={team.id} value={team.id}>
                    {team.name}
                  </option>
                ))}
              </select>
              {teams.isError && (
                <p className="text-xs text-destructive">
                  Could not load team choices. Try again.
                </p>
              )}
            </div>
          )}
          {entry?.source_issue_id && (
            <p className="text-xs text-muted-foreground">
              The source investigation remains linked to this lesson.
            </p>
          )}
          {error && (
            <p role="alert" className="text-sm text-destructive">
              {error} Close and reopen to load the latest proposal.
            </p>
          )}
          <div className="flex flex-wrap justify-end gap-2">
            <Button
              type="button"
              variant="ghost"
              disabled={change.isPending}
              onClick={onClose}
            >
              Cancel
            </Button>
            <Button
              type="submit"
              variant="outline"
              disabled={!valid || change.isPending}
            >
              {change.isPending && (
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
              )}
              Save proposal
            </Button>
            {entry && !correction && (
              <Button
                type="button"
                disabled={!valid || change.isPending}
                onClick={() => void save(true)}
              >
                Approve knowledge
              </Button>
            )}
          </div>
        </form>
      </DialogContent>
    </Dialog>
  );
}
