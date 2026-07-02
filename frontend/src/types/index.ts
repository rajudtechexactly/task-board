export type Role = "super_admin" | "admin" | "member";

export type TaskStatus = "todo" | "in_progress" | "done";

export type TaskPriority = "low" | "medium" | "high" | "urgent";

export interface User {
  id: number;
  name: string;
  email: string;
  role: Role;
  created_at: string;
  updated_at: string;
}

export interface UserBrief {
  id: number;
  name: string;
  email: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Project {
  id: number;
  name: string;
  description: string | null;
  created_by: number;
  creator?: UserBrief | null;
  created_at: string;
  updated_at: string;
}

export interface Task {
  id: number;
  project_id: number;
  title: string;
  description: string | null;
  status: TaskStatus;
  priority: TaskPriority;
  due_date: string | null;
  assigned_to: number | null;
  created_by: number;
  position: number;
  assignee?: UserBrief | null;
  creator?: UserBrief | null;
  created_at: string;
  updated_at: string;
}

export interface BoardColumn {
  id: number;
  name: string;
  status: TaskStatus;
  position: number;
  tasks: Task[];
}

export interface Board {
  project_id: number;
  project_name: string;
  columns: BoardColumn[];
}

export interface Comment {
  id: number;
  task_id: number;
  user_id: number;
  comment: string;
  user?: UserBrief | null;
  created_at: string;
  updated_at: string;
}

export interface ActivityLog {
  id: number;
  user_id: number;
  project_id: number | null;
  task_id: number | null;
  action: string;
  user?: UserBrief | null;
  created_at: string;
}

export interface Paginated<T> {
  items: T[];
  total: number;
  page: number;
  size: number;
  pages: number;
}
