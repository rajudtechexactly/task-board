import { useDrag } from "react-dnd";
import type { Task } from "../../types";
import { PriorityBadge } from "../Badge";
import Avatar from "../Avatar";
import { formatDate, isOverdue } from "../../utils/format";

export const TASK_DND_TYPE = "TASK";

export interface TaskDragItem {
  id: number;
  status: Task["status"];
}

export default function TaskCard({
  task,
  onClick,
}: {
  task: Task;
  onClick: () => void;
}) {
  const [{ isDragging }, drag] = useDrag<
    TaskDragItem,
    void,
    { isDragging: boolean }
  >(() => ({
    type: TASK_DND_TYPE,
    item: { id: task.id, status: task.status },
    collect: (monitor) => ({ isDragging: monitor.isDragging() }),
  }), [task.id, task.status]);

  const overdue = isOverdue(task.due_date) && task.status !== "done";

  return (
    <div
      ref={drag}
      onClick={onClick}
      className={`card cursor-pointer p-3 transition hover:shadow-md ${
        isDragging ? "opacity-40" : ""
      }`}
    >
      <div className="flex items-start justify-between gap-2">
        <p className="text-sm font-medium text-slate-800">{task.title}</p>
        <PriorityBadge priority={task.priority} />
      </div>
      {task.description && (
        <p className="mt-1 line-clamp-2 text-xs text-slate-500">{task.description}</p>
      )}
      <div className="mt-3 flex items-center justify-between">
        <span
          className={`text-xs ${overdue ? "font-medium text-red-600" : "text-slate-400"}`}
        >
          {task.due_date ? `Due ${formatDate(task.due_date)}` : "No due date"}
        </span>
        {task.assignee ? (
          <Avatar name={task.assignee.name} size="sm" />
        ) : (
          <span className="text-xs text-slate-400">Unassigned</span>
        )}
      </div>
    </div>
  );
}
