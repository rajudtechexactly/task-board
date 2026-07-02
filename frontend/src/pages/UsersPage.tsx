import { Navigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { useChangeRole, useManagedUsers } from "../hooks/useUsersAdmin";
import { useToast } from "../components/Toast";
import { apiErrorMessage } from "../services/api";
import Spinner from "../components/Spinner";
import EmptyState from "../components/EmptyState";
import Avatar from "../components/Avatar";
import RoleBadge, { ROLE_LABELS } from "../components/RoleBadge";
import { formatDate } from "../utils/format";
import type { Role } from "../types";

const ASSIGNABLE_ROLES: Role[] = ["super_admin", "admin", "member"];

export default function UsersPage() {
  const { user } = useAuth();
  const { notify } = useToast();
  const isSuperAdmin = user?.role === "super_admin";

  const { data: users, isLoading, isError } = useManagedUsers(!!isSuperAdmin);
  const changeRole = useChangeRole();

  if (!isSuperAdmin) {
    return <Navigate to="/projects" replace />;
  }

  const handleRoleChange = async (userId: number, role: Role) => {
    try {
      await changeRole.mutateAsync({ userId, role });
      notify("Role updated", "success");
    } catch (err) {
      notify(apiErrorMessage(err), "error");
    }
  };

  return (
    <div>
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-slate-800">User Management</h1>
        <p className="text-sm text-slate-500">
          Promote or demote users. Only super admins can manage roles.
        </p>
      </div>

      {isLoading ? (
        <Spinner label="Loading users..." />
      ) : isError ? (
        <EmptyState title="Failed to load users" />
      ) : !users || users.length === 0 ? (
        <EmptyState title="No users found" />
      ) : (
        <div className="card overflow-hidden">
          <table className="w-full text-left text-sm">
            <thead className="border-b border-slate-200 bg-slate-50 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-4 py-3">User</th>
                <th className="px-4 py-3">Email</th>
                <th className="px-4 py-3">Current role</th>
                <th className="px-4 py-3">Joined</th>
                <th className="px-4 py-3">Change role</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {users.map((u) => {
                const isSelf = u.id === user?.id;
                return (
                  <tr key={u.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3">
                      <div className="flex items-center gap-2">
                        <Avatar name={u.name} size="sm" />
                        <span className="font-medium text-slate-700">
                          {u.name}
                          {isSelf && (
                            <span className="ml-1 text-xs text-slate-400">(you)</span>
                          )}
                        </span>
                      </div>
                    </td>
                    <td className="px-4 py-3 text-slate-600">{u.email}</td>
                    <td className="px-4 py-3">
                      <RoleBadge role={u.role} />
                    </td>
                    <td className="px-4 py-3 text-slate-500">
                      {formatDate(u.created_at)}
                    </td>
                    <td className="px-4 py-3">
                      {isSelf ? (
                        <span className="text-xs text-slate-400">
                          Cannot change own role
                        </span>
                      ) : (
                        <select
                          className="input w-40"
                          value={u.role}
                          disabled={changeRole.isPending}
                          onChange={(e) =>
                            handleRoleChange(u.id, e.target.value as Role)
                          }
                        >
                          {ASSIGNABLE_ROLES.map((r) => (
                            <option key={r} value={r}>
                              {ROLE_LABELS[r]}
                            </option>
                          ))}
                        </select>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
