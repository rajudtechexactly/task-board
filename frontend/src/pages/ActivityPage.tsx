import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useActivities } from "../hooks/useBoardAndTasks";
import { useProject } from "../hooks/useProjects";
import Spinner from "../components/Spinner";
import EmptyState from "../components/EmptyState";
import Avatar from "../components/Avatar";
import { formatDateTime } from "../utils/format";

export default function ActivityPage() {
  const { projectId } = useParams();
  const id = Number(projectId);
  const [page, setPage] = useState(1);
  const { data: project } = useProject(id);
  const { data, isLoading, isError } = useActivities(id, page);

  return (
    <div>
      <div className="mb-5">
        <div className="flex items-center gap-2 text-sm text-slate-500">
          <Link to="/projects" className="hover:text-brand-600">
            Projects
          </Link>
          <span>/</span>
          <Link to={`/projects/${id}/board`} className="hover:text-brand-600">
            {project?.name ?? "Board"}
          </Link>
          <span>/</span>
          <span className="font-medium text-slate-700">Activity</span>
        </div>
        <h1 className="text-2xl font-bold text-slate-800">Activity Log</h1>
      </div>

      {isLoading ? (
        <Spinner label="Loading activity..." />
      ) : isError ? (
        <EmptyState title="Failed to load activity" />
      ) : data && data.items.length === 0 ? (
        <EmptyState
          title="No activity yet"
          description="Actions on this project will show up here."
        />
      ) : (
        <div className="card divide-y divide-slate-100">
          {data?.items.map((activity) => (
            <div key={activity.id} className="flex items-center gap-3 px-4 py-3">
              <Avatar name={activity.user?.name ?? "?"} size="sm" />
              <div className="flex-1">
                <p className="text-sm text-slate-700">{activity.action}</p>
              </div>
              <span className="text-xs text-slate-400">
                {formatDateTime(activity.created_at)}
              </span>
            </div>
          ))}
        </div>
      )}

      {data && data.pages > 1 && (
        <div className="mt-6 flex items-center justify-center gap-2">
          <button
            className="btn-secondary"
            disabled={page <= 1}
            onClick={() => setPage((p) => p - 1)}
          >
            Previous
          </button>
          <span className="text-sm text-slate-500">
            Page {data.page} of {data.pages}
          </span>
          <button
            className="btn-secondary"
            disabled={page >= data.pages}
            onClick={() => setPage((p) => p + 1)}
          >
            Next
          </button>
        </div>
      )}
    </div>
  );
}
