import { useState } from "react";
import { Link } from "react-router-dom";
import {
  useCreateProject,
  useDeleteProject,
  useProjects,
  useUpdateProject,
} from "../hooks/useProjects";
import { useAuth } from "../contexts/AuthContext";
import { useToast } from "../components/Toast";
import { apiErrorMessage } from "../services/api";
import { isAdminRole } from "../utils/roles";
import Spinner from "../components/Spinner";
import EmptyState from "../components/EmptyState";
import Modal from "../components/Modal";
import Avatar from "../components/Avatar";
import { formatDate } from "../utils/format";
import type { Project } from "../types";

export default function ProjectsPage() {
  const { user } = useAuth();
  const { notify } = useToast();
  const isAdmin = isAdminRole(user?.role);

  const [page, setPage] = useState(1);
  const [search, setSearch] = useState("");
  const [searchInput, setSearchInput] = useState("");
  const { data, isLoading, isError } = useProjects(page, search);

  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<Project | null>(null);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");

  const createMutation = useCreateProject();
  const updateMutation = useUpdateProject();
  const deleteMutation = useDeleteProject();

  const openCreate = () => {
    setEditing(null);
    setName("");
    setDescription("");
    setModalOpen(true);
  };

  const openEdit = (project: Project) => {
    setEditing(project);
    setName(project.name);
    setDescription(project.description ?? "");
    setModalOpen(true);
  };

  const handleSubmit = async () => {
    if (!name.trim()) return;
    try {
      if (editing) {
        await updateMutation.mutateAsync({
          id: editing.id,
          data: { name, description },
        });
        notify("Project updated", "success");
      } else {
        await createMutation.mutateAsync({ name, description });
        notify("Project created", "success");
      }
      setModalOpen(false);
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const handleDelete = async (project: Project) => {
    if (!confirm(`Delete project "${project.name}"? This cannot be undone.`)) return;
    try {
      await deleteMutation.mutateAsync(project.id);
      notify("Project deleted", "success");
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const submitSearch = (e: React.FormEvent) => {
    e.preventDefault();
    setPage(1);
    setSearch(searchInput.trim());
  };

  return (
    <div>
      <div className="mb-6 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-800">Projects</h1>
          <p className="text-sm text-slate-500">
            {data ? `${data.total} project${data.total === 1 ? "" : "s"}` : " "}
          </p>
        </div>
        <div className="flex items-center gap-2">
          <form onSubmit={submitSearch} className="flex items-center gap-2">
            <input
              className="input w-48"
              placeholder="Search projects..."
              value={searchInput}
              onChange={(e) => setSearchInput(e.target.value)}
            />
            <button type="submit" className="btn-secondary">
              Search
            </button>
          </form>
          {isAdmin && (
            <button onClick={openCreate} className="btn-primary">
              + New Project
            </button>
          )}
        </div>
      </div>

      {isLoading ? (
        <Spinner label="Loading projects..." />
      ) : isError ? (
        <EmptyState title="Failed to load projects" description="Please try again." />
      ) : data && data.items.length === 0 ? (
        <EmptyState
          title="No projects yet"
          description={
            isAdmin
              ? "Create your first project to get started."
              : "No projects have been created yet."
          }
          action={
            isAdmin ? (
              <button onClick={openCreate} className="btn-primary">
                + New Project
              </button>
            ) : undefined
          }
        />
      ) : (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {data?.items.map((project) => (
            <div key={project.id} className="card flex flex-col p-5">
              <div className="flex items-start justify-between gap-2">
                <Link
                  to={`/projects/${project.id}/board`}
                  className="text-lg font-semibold text-slate-800 hover:text-brand-700"
                >
                  {project.name}
                </Link>
                {(isAdmin || project.created_by === user?.id) && (
                  <div className="flex items-center gap-1">
                    <button
                      onClick={() => openEdit(project)}
                      className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-600"
                      title="Edit"
                    >
                      ✎
                    </button>
                    <button
                      onClick={() => handleDelete(project)}
                      className="rounded p-1 text-slate-400 hover:bg-red-50 hover:text-red-600"
                      title="Delete"
                    >
                      🗑
                    </button>
                  </div>
                )}
              </div>
              <p className="mt-1 line-clamp-2 min-h-[2.5rem] text-sm text-slate-500">
                {project.description || "No description"}
              </p>
              <div className="mt-4 flex items-center justify-between border-t border-slate-100 pt-3">
                <div className="flex items-center gap-2 text-xs text-slate-500">
                  {project.creator && <Avatar name={project.creator.name} size="sm" />}
                  <span>{formatDate(project.created_at)}</span>
                </div>
                <Link
                  to={`/projects/${project.id}/board`}
                  className="text-sm font-medium text-brand-600 hover:underline"
                >
                  Open board →
                </Link>
              </div>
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

      <Modal
        open={modalOpen}
        title={editing ? "Edit Project" : "New Project"}
        onClose={() => setModalOpen(false)}
        footer={
          <>
            <button className="btn-secondary" onClick={() => setModalOpen(false)}>
              Cancel
            </button>
            <button
              className="btn-primary"
              onClick={handleSubmit}
              disabled={createMutation.isPending || updateMutation.isPending}
            >
              {editing ? "Save changes" : "Create"}
            </button>
          </>
        }
      >
        <div className="space-y-4">
          <div>
            <label className="label">Name</label>
            <input
              className="input"
              value={name}
              onChange={(e) => setName(e.target.value)}
              autoFocus
            />
          </div>
          <div>
            <label className="label">Description</label>
            <textarea
              className="input min-h-[100px]"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
            />
          </div>
        </div>
      </Modal>
    </div>
  );
}
