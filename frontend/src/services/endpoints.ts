import api from "./api";
import type {
  ActivityLog,
  AuthResponse,
  Board,
  Comment,
  Paginated,
  Project,
  Role,
  Task,
  TaskPriority,
  TaskStatus,
  User,
  UserBrief,
} from "../types";

// ---- Auth ----
export const authApi = {
  register: (data: { name: string; email: string; password: string }) =>
    api.post<AuthResponse>("/auth/register", data).then((r) => r.data),
  login: (data: { email: string; password: string }) =>
    api.post<AuthResponse>("/auth/login", data).then((r) => r.data),
  me: () => api.get<User>("/auth/me").then((r) => r.data),
  logout: () => api.post("/auth/logout").then((r) => r.data),
};

// ---- Users ----
export const usersApi = {
  list: () => api.get<UserBrief[]>("/users").then((r) => r.data),
  manage: () => api.get<User[]>("/users/manage").then((r) => r.data),
  changeRole: (userId: number, role: Role) =>
    api.put<User>(`/users/${userId}/role`, { role }).then((r) => r.data),
};

// ---- Projects ----
export const projectsApi = {
  list: (params: { page?: number; size?: number; search?: string } = {}) =>
    api.get<Paginated<Project>>("/projects", { params }).then((r) => r.data),
  get: (id: number) => api.get<Project>(`/projects/${id}`).then((r) => r.data),
  create: (data: { name: string; description?: string }) =>
    api.post<Project>("/projects", data).then((r) => r.data),
  update: (id: number, data: { name?: string; description?: string }) =>
    api.put<Project>(`/projects/${id}`, data).then((r) => r.data),
  remove: (id: number) => api.delete(`/projects/${id}`).then((r) => r.data),
  board: (id: number) =>
    api.get<Board>(`/projects/${id}/board`).then((r) => r.data),
  activities: (id: number, params: { page?: number; size?: number } = {}) =>
    api
      .get<Paginated<ActivityLog>>(`/projects/${id}/activities`, { params })
      .then((r) => r.data),
};

// ---- Tasks ----
export interface TaskPayload {
  project_id: number;
  title: string;
  description?: string | null;
  priority?: TaskPriority;
  due_date?: string | null;
  assigned_to?: number | null;
  status?: TaskStatus;
}

export const tasksApi = {
  list: (params: {
    page?: number;
    size?: number;
    project_id?: number;
    status?: TaskStatus;
    assigned_to?: number;
    search?: string;
  } = {}) => api.get<Paginated<Task>>("/tasks", { params }).then((r) => r.data),
  get: (id: number) => api.get<Task>(`/tasks/${id}`).then((r) => r.data),
  create: (data: TaskPayload) =>
    api.post<Task>("/tasks", data).then((r) => r.data),
  update: (id: number, data: Partial<Omit<TaskPayload, "project_id">>) =>
    api.put<Task>(`/tasks/${id}`, data).then((r) => r.data),
  remove: (id: number) => api.delete(`/tasks/${id}`).then((r) => r.data),
  changeStatus: (id: number, status: TaskStatus) =>
    api.put<Task>(`/tasks/${id}/status`, { status }).then((r) => r.data),
  move: (data: { task_id: number; status: TaskStatus; position: number }) =>
    api.put<Task>("/board/task/move", data).then((r) => r.data),
};

// ---- Comments ----
export const commentsApi = {
  list: (taskId: number, params: { page?: number; size?: number } = {}) =>
    api
      .get<Paginated<Comment>>(`/tasks/${taskId}/comments`, { params })
      .then((r) => r.data),
  create: (taskId: number, comment: string) =>
    api
      .post<Comment>(`/tasks/${taskId}/comments`, { comment })
      .then((r) => r.data),
  update: (commentId: number, comment: string) =>
    api.put<Comment>(`/comments/${commentId}`, { comment }).then((r) => r.data),
  remove: (commentId: number) =>
    api.delete(`/comments/${commentId}`).then((r) => r.data),
};
