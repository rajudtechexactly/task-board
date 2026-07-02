import type { Role } from "../types";

const ROLE_STYLES: Record<Role, string> = {
  super_admin: "bg-purple-100 text-purple-700",
  admin: "bg-brand-100 text-brand-700",
  member: "bg-slate-100 text-slate-600",
};

export const ROLE_LABELS: Record<Role, string> = {
  super_admin: "Super Admin",
  admin: "Admin",
  member: "Member",
};

export default function RoleBadge({ role }: { role: Role }) {
  return (
    <span
      className={`rounded px-2 py-0.5 text-xs font-medium ${ROLE_STYLES[role]}`}
    >
      {ROLE_LABELS[role]}
    </span>
  );
}
