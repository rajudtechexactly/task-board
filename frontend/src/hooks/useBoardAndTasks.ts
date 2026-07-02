import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import {
  commentsApi,
  projectsApi,
  tasksApi,
  usersApi,
  type TaskPayload,
} from "../services/endpoints";
import type { TaskStatus } from "../types";

export function useBoard(projectId: number) {
  return useQuery({
    queryKey: ["board", projectId],
    queryFn: () => projectsApi.board(projectId),
    enabled: Number.isFinite(projectId),
  });
}

export function useUsers() {
  return useQuery({
    queryKey: ["users"],
    queryFn: usersApi.list,
    staleTime: 5 * 60_000,
  });
}

export function useActivities(projectId: number, page: number) {
  return useQuery({
    queryKey: ["activities", projectId, page],
    queryFn: () => projectsApi.activities(projectId, { page, size: 20 }),
    enabled: Number.isFinite(projectId),
  });
}

function invalidateBoard(qc: ReturnType<typeof useQueryClient>, projectId: number) {
  qc.invalidateQueries({ queryKey: ["board", projectId] });
  qc.invalidateQueries({ queryKey: ["activities", projectId] });
}

export function useCreateTask(projectId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: TaskPayload) => tasksApi.create(data),
    onSuccess: () => invalidateBoard(qc, projectId),
  });
}

export function useUpdateTask(projectId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({
      id,
      data,
    }: {
      id: number;
      data: Partial<Omit<TaskPayload, "project_id">>;
    }) => tasksApi.update(id, data),
    onSuccess: () => invalidateBoard(qc, projectId),
  });
}

export function useDeleteTask(projectId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => tasksApi.remove(id),
    onSuccess: () => invalidateBoard(qc, projectId),
  });
}

export function useMoveTask(projectId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (data: { task_id: number; status: TaskStatus; position: number }) =>
      tasksApi.move(data),
    onSuccess: () => invalidateBoard(qc, projectId),
  });
}

export function useComments(taskId: number | null) {
  return useQuery({
    queryKey: ["comments", taskId],
    queryFn: () => commentsApi.list(taskId as number, { size: 100 }),
    enabled: taskId !== null,
  });
}

export function useAddComment(taskId: number, projectId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (comment: string) => commentsApi.create(taskId, comment),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["comments", taskId] });
      qc.invalidateQueries({ queryKey: ["activities", projectId] });
    },
  });
}

export function useUpdateComment(taskId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, comment }: { id: number; comment: string }) =>
      commentsApi.update(id, comment),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["comments", taskId] }),
  });
}

export function useDeleteComment(taskId: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => commentsApi.remove(id),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["comments", taskId] }),
  });
}
