import type { Role } from "../types";

/** True for admins and super admins (super admin is a superset of admin). */
export function isAdminRole(role: Role | undefined | null): boolean {
  return role === "admin" || role === "super_admin";
}

export function isSuperAdminRole(role: Role | undefined | null): boolean {
  return role === "super_admin";
}
