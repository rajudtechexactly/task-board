import { useEffect, useState } from "react";
import Modal from "./Modal";
import { useToast } from "./Toast";
import { apiErrorMessage } from "../services/api";
import {
  useCreateTask,
  useUpdateTask,
  useUsers,
} from "../hooks/useBoardAndTasks";
import { toDateInputValue } from "../utils/format";
import type { Task, TaskPriority, TaskStatus } from "../types";

const PRIORITIES: TaskPriority[] = ["low", "medium", "high", "urgent"];
const STATUSES: { value: TaskStatus; label: string }[] = [
  { value: "todo", label: "Todo" },
  { value: "in_progress", label: "In Progress" },
  { value: "done", label: "Done" },
];

interface Props {
  open: boolean;
  onClose: () => void;
  projectId: number;
  task?: Task | null;
  defaultStatus?: TaskStatus;
}

export default function TaskFormModal({
  open,
  onClose,
  projectId,
  task,
  defaultStatus = "todo",
}: Props) {
  const { notify } = useToast();
  const { data: users } = useUsers();
  const createTask = useCreateTask(projectId);
  const updateTask = useUpdateTask(projectId);

  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] = useState<TaskPriority>("medium");
  const [status, setStatus] = useState<TaskStatus>(defaultStatus);
  const [dueDate, setDueDate] = useState("");
  const [assignedTo, setAssignedTo] = useState<string>("");

  useEffect(() => {
    if (!open) return;
    if (task) {
      setTitle(task.title);
      setDescription(task.description ?? "");
      setPriority(task.priority);
      setStatus(task.status);
      setDueDate(toDateInputValue(task.due_date));
      setAssignedTo(task.assigned_to ? String(task.assigned_to) : "");
    } else {
      setTitle("");
      setDescription("");
      setPriority("medium");
      setStatus(defaultStatus);
      setDueDate("");
      setAssignedTo("");
    }
  }, [open, task, defaultStatus]);

  const handleSubmit = async () => {
    if (!title.trim()) {
      notify("Title is required", "error");
      return;
    }
    const payload = {
      title,
      description: description || null,
      priority,
      status,
      due_date: dueDate ? new Date(dueDate).toISOString() : null,
      assigned_to: assignedTo ? Number(assignedTo) : null,
    };
    try {
      if (task) {
        await updateTask.mutateAsync({ id: task.id, data: payload });
        notify("Task updated", "success");
      } else {
        await createTask.mutateAsync({ project_id: projectId, ...payload });
        notify("Task created", "success");
      }
      onClose();
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  return (
    <Modal
      open={open}
      title={task ? "Edit Task" : "New Task"}
      onClose={onClose}
      footer={
        <>
          <button className="btn-secondary" onClick={onClose}>
            Cancel
          </button>
          <button
            className="btn-primary"
            onClick={handleSubmit}
            disabled={createTask.isPending || updateTask.isPending}
          >
            {task ? "Save changes" : "Create task"}
          </button>
        </>
      }
    >
      <div className="space-y-4">
        <div>
          <label className="label">Title</label>
          <input
            className="input"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            autoFocus
          />
        </div>
        <div>
          <label className="label">Description</label>
          <textarea
            className="input min-h-[80px]"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
        </div>
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="label">Priority</label>
            <select
              className="input capitalize"
              value={priority}
              onChange={(e) => setPriority(e.target.value as TaskPriority)}
            >
              {PRIORITIES.map((p) => (
                <option key={p} value={p} className="capitalize">
                  {p}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="label">Status</label>
            <select
              className="input"
              value={status}
              onChange={(e) => setStatus(e.target.value as TaskStatus)}
            >
              {STATUSES.map((s) => (
                <option key={s.value} value={s.value}>
                  {s.label}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="label">Due date</label>
            <input
              type="date"
              className="input"
              value={dueDate}
              onChange={(e) => setDueDate(e.target.value)}
            />
          </div>
          <div>
            <label className="label">Assignee</label>
            <select
              className="input"
              value={assignedTo}
              onChange={(e) => setAssignedTo(e.target.value)}
            >
              <option value="">Unassigned</option>
              {users?.map((u) => (
                <option key={u.id} value={u.id}>
                  {u.name}
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>
    </Modal>
  );
}
