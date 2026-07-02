import { useDrop } from "react-dnd";
import type { BoardColumn, Task, TaskStatus } from "../../types";
import TaskCard, { TASK_DND_TYPE, type TaskDragItem } from "./TaskCard";

const COLUMN_ACCENT: Record<TaskStatus, string> = {
  todo: "border-t-slate-400",
  in_progress: "border-t-indigo-500",
  done: "border-t-green-500",
};

export default function Column({
  column,
  onDropTask,
  onTaskClick,
}: {
  column: BoardColumn;
  onDropTask: (taskId: number, status: TaskStatus) => void;
  onTaskClick: (task: Task) => void;
}) {
  const [{ isOver, canDrop }, drop] = useDrop<
    TaskDragItem,
    void,
    { isOver: boolean; canDrop: boolean }
  >(() => ({
    accept: TASK_DND_TYPE,
    drop: (item) => {
      if (item.status !== column.status) {
        onDropTask(item.id, column.status);
      }
    },
    collect: (monitor) => ({
      isOver: monitor.isOver(),
      canDrop: monitor.canDrop(),
    }),
  }), [column.status]);

  return (
    <div className="flex w-full min-w-[280px] flex-col">
      <div
        className={`mb-3 flex items-center justify-between rounded-t-md border-t-4 bg-white px-3 py-2 shadow-sm ${COLUMN_ACCENT[column.status]}`}
      >
        <h3 className="text-sm font-semibold text-slate-700">{column.name}</h3>
        <span className="rounded-full bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600">
          {column.tasks.length}
        </span>
      </div>
      <div
        ref={drop}
        className={`flex min-h-[200px] flex-1 flex-col gap-2 rounded-md p-2 transition ${
          isOver && canDrop ? "bg-brand-50 ring-2 ring-brand-300" : "bg-slate-200/40"
        }`}
      >
        {column.tasks.length === 0 ? (
          <p className="py-6 text-center text-xs text-slate-400">Drop tasks here</p>
        ) : (
          column.tasks.map((task) => (
            <TaskCard key={task.id} task={task} onClick={() => onTaskClick(task)} />
          ))
        )}
      </div>
    </div>
  );
}
