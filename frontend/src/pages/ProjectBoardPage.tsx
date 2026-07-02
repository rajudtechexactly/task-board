import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useBoard, useMoveTask } from "../hooks/useBoardAndTasks";
import { useProject } from "../hooks/useProjects";
import { useToast } from "../components/Toast";
import { apiErrorMessage } from "../services/api";
import Spinner from "../components/Spinner";
import EmptyState from "../components/EmptyState";
import Column from "../components/kanban/Column";
import TaskFormModal from "../components/TaskFormModal";
import TaskDetailModal from "../components/TaskDetailModal";
import type { Task, TaskStatus } from "../types";

export default function ProjectBoardPage() {
  const { projectId } = useParams();
  const id = Number(projectId);
  const { notify } = useToast();

  const { data: project } = useProject(id);
  const { data: board, isLoading, isError } = useBoard(id);
  const moveTask = useMoveTask(id);

  const [formOpen, setFormOpen] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);

  const handleDrop = async (taskId: number, status: TaskStatus) => {
    try {
      await moveTask.mutateAsync({ task_id: taskId, status, position: 0 });
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  const openCreate = () => {
    setEditingTask(null);
    setFormOpen(true);
  };

  const openEditFromDetail = () => {
    if (selectedTask) {
      setEditingTask(selectedTask);
      setSelectedTask(null);
      setFormOpen(true);
    }
  };

  // Keep the detail modal's task in sync with the freshest board data.
  const liveSelectedTask =
    selectedTask &&
    board?.columns
      .flatMap((c) => c.tasks)
      .find((t) => t.id === selectedTask.id);

  return (
    <div>
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <div className="flex items-center gap-2 text-sm text-slate-500">
            <Link to="/projects" className="hover:text-brand-600">
              Projects
            </Link>
            <span>/</span>
            <span className="font-medium text-slate-700">
              {project?.name ?? board?.project_name ?? "Board"}
            </span>
          </div>
          <h1 className="text-2xl font-bold text-slate-800">
            {project?.name ?? board?.project_name ?? "Board"}
          </h1>
        </div>
        <div className="flex items-center gap-2">
          <Link to={`/projects/${id}/activity`} className="btn-secondary">
            Activity
          </Link>
          <button className="btn-primary" onClick={openCreate}>
            + New Task
          </button>
        </div>
      </div>

      {isLoading ? (
        <Spinner label="Loading board..." />
      ) : isError ? (
        <EmptyState title="Failed to load board" description="Please try again." />
      ) : board ? (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
          {board.columns.map((column) => (
            <Column
              key={column.id}
              column={column}
              onDropTask={handleDrop}
              onTaskClick={(task) => setSelectedTask(task)}
            />
          ))}
        </div>
      ) : null}

      <TaskFormModal
        open={formOpen}
        onClose={() => setFormOpen(false)}
        projectId={id}
        task={editingTask}
      />

      {liveSelectedTask && (
        <TaskDetailModal
          task={liveSelectedTask}
          onClose={() => setSelectedTask(null)}
          onEdit={openEditFromDetail}
        />
      )}
    </div>
  );
}
