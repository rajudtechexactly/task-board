import { useState } from "react";
import Modal from "./Modal";
import Avatar from "./Avatar";
import { PriorityBadge, StatusBadge } from "./Badge";
import { useToast } from "./Toast";
import { useAuth } from "../contexts/AuthContext";
import { apiErrorMessage } from "../services/api";
import {
  useAddComment,
  useComments,
  useDeleteComment,
  useDeleteTask,
  useUpdateComment,
} from "../hooks/useBoardAndTasks";
import { formatDate, relativeTime } from "../utils/format";
import { isAdminRole } from "../utils/roles";
import type { Task } from "../types";

interface Props {
  task: Task;
  onClose: () => void;
  onEdit: () => void;
}

export default function TaskDetailModal({ task, onClose, onEdit }: Props) {
  const { user } = useAuth();
  const { notify } = useToast();
  const { data: comments, isLoading } = useComments(task.id);
  const addComment = useAddComment(task.id, task.project_id);
  const updateComment = useUpdateComment(task.id);
  const deleteComment = useDeleteComment(task.id);
  const deleteTask = useDeleteTask(task.project_id);

  const [newComment, setNewComment] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editText, setEditText] = useState("");

  const canManageTask = isAdminRole(user?.role) || task.created_by === user?.id;

  const handleAdd = async () => {
    if (!newComment.trim()) return;
    try {
      await addComment.mutateAsync(newComment.trim());
      setNewComment("");
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const handleUpdate = async (id: number) => {
    if (!editText.trim()) return;
    try {
      await updateComment.mutateAsync({ id, comment: editText.trim() });
      setEditingId(null);
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const handleDeleteComment = async (id: number) => {
    if (!confirm("Delete this comment?")) return;
    try {
      await deleteComment.mutateAsync(id);
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const handleDeleteTask = async () => {
    if (!confirm(`Delete task "${task.title}"?`)) return;
    try {
      await deleteTask.mutateAsync(task.id);
      notify("Task deleted", "success");
      onClose();
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  return (
    <Modal open title="Task Details" onClose={onClose}>
      <div className="space-y-4">
        <div>
          <div className="flex items-start justify-between gap-2">
            <h2 className="text-lg font-semibold text-slate-800">{task.title}</h2>
            <div className="flex shrink-0 gap-2">
              <StatusBadge status={task.status} />
              <PriorityBadge priority={task.priority} />
            </div>
          </div>
          {task.description ? (
            <p className="mt-2 whitespace-pre-wrap text-sm text-slate-600">
              {task.description}
            </p>
          ) : (
            <p className="mt-2 text-sm italic text-slate-400">No description</p>
          )}
        </div>

        <div className="grid grid-cols-2 gap-3 rounded-md bg-slate-50 p-3 text-sm">
          <div>
            <p className="text-xs text-slate-400">Assignee</p>
            <div className="mt-1 flex items-center gap-2">
              {task.assignee ? (
                <>
                  <Avatar name={task.assignee.name} size="sm" />
                  <span>{task.assignee.name}</span>
                </>
              ) : (
                <span className="text-slate-400">Unassigned</span>
              )}
            </div>
          </div>
          <div>
            <p className="text-xs text-slate-400">Due date</p>
            <p className="mt-1">{formatDate(task.due_date)}</p>
          </div>
          <div>
            <p className="text-xs text-slate-400">Created by</p>
            <p className="mt-1">{task.creator?.name ?? "—"}</p>
          </div>
          <div>
            <p className="text-xs text-slate-400">Created</p>
            <p className="mt-1">{formatDate(task.created_at)}</p>
          </div>
        </div>

        <div className="flex gap-2">
          <button className="btn-secondary" onClick={onEdit}>
            Edit task
          </button>
          {canManageTask && (
            <button className="btn-danger" onClick={handleDeleteTask}>
              Delete task
            </button>
          )}
        </div>

        <div className="border-t border-slate-200 pt-4">
          <h3 className="mb-2 text-sm font-semibold text-slate-700">
            Comments {comments ? `(${comments.total})` : ""}
          </h3>

          <div className="mb-3 flex gap-2">
            <input
              className="input"
              placeholder="Write a comment..."
              value={newComment}
              onChange={(e) => setNewComment(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleAdd()}
            />
            <button
              className="btn-primary"
              onClick={handleAdd}
              disabled={addComment.isPending}
            >
              Send
            </button>
          </div>

          <div className="max-h-60 space-y-3 overflow-y-auto pr-1">
            {isLoading ? (
              <p className="text-sm text-slate-400">Loading comments...</p>
            ) : comments && comments.items.length > 0 ? (
              comments.items.map((c) => {
                const mine = c.user_id === user?.id || isAdminRole(user?.role);
                return (
                  <div key={c.id} className="flex gap-2">
                    <Avatar name={c.user?.name ?? "?"} size="sm" />
                    <div className="flex-1">
                      <div className="flex items-center gap-2">
                        <span className="text-sm font-medium text-slate-700">
                          {c.user?.name ?? "Unknown"}
                        </span>
                        <span className="text-xs text-slate-400">
                          {relativeTime(c.created_at)}
                        </span>
                      </div>
                      {editingId === c.id ? (
                        <div className="mt-1 flex gap-2">
                          <input
                            className="input"
                            value={editText}
                            onChange={(e) => setEditText(e.target.value)}
                          />
                          <button
                            className="btn-primary"
                            onClick={() => handleUpdate(c.id)}
                          >
                            Save
                          </button>
                          <button
                            className="btn-secondary"
                            onClick={() => setEditingId(null)}
                          >
                            Cancel
                          </button>
                        </div>
                      ) : (
                        <p className="text-sm text-slate-600">{c.comment}</p>
                      )}
                      {mine && editingId !== c.id && (
                        <div className="mt-1 flex gap-2 text-xs">
                          <button
                            className="text-slate-400 hover:text-brand-600"
                            onClick={() => {
                              setEditingId(c.id);
                              setEditText(c.comment);
                            }}
                          >
                            Edit
                          </button>
                          <button
                            className="text-slate-400 hover:text-red-600"
                            onClick={() => handleDeleteComment(c.id)}
                          >
                            Delete
                          </button>
                        </div>
                      )}
                    </div>
                  </div>
                );
              })
            ) : (
              <p className="text-sm text-slate-400">No comments yet.</p>
            )}
          </div>
        </div>
      </div>
    </Modal>
  );
}
