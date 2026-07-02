import { Link, NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import Avatar from "../components/Avatar";
import { ROLE_LABELS } from "../components/RoleBadge";

export default function MainLayout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const isSuperAdmin = user?.role === "super_admin";

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-40 border-b border-slate-200 bg-white">
        <div className="mx-auto flex h-14 max-w-7xl items-center justify-between px-4">
          <div className="flex items-center gap-6">
            <Link to="/" className="flex items-center gap-2 font-bold text-brand-700">
              <span className="grid h-7 w-7 place-items-center rounded bg-brand-600 text-white">
                T
              </span>
              TaskBoard
            </Link>
            <nav className="hidden items-center gap-1 sm:flex">
              <NavItem to="/projects" label="Projects" />
              {isSuperAdmin && <NavItem to="/users" label="Users" />}
            </nav>
          </div>
          <div className="flex items-center gap-3">
            {user && (
              <>
                <div className="hidden items-center gap-2 sm:flex">
                  <Avatar name={user.name} />
                  <div className="leading-tight">
                    <p className="text-sm font-medium text-slate-700">{user.name}</p>
                    <p className="text-xs text-slate-400">{ROLE_LABELS[user.role]}</p>
                  </div>
                </div>
                <button onClick={handleLogout} className="btn-secondary">
                  Logout
                </button>
              </>
            )}
          </div>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-4 py-6">
        <Outlet />
      </main>
    </div>
  );
}

function NavItem({ to, label }: { to: string; label: string }) {
  return (
    <NavLink
      to={to}
      className={({ isActive }) =>
        `rounded-md px-3 py-1.5 text-sm font-medium ${
          isActive
            ? "bg-brand-50 text-brand-700"
            : "text-slate-600 hover:bg-slate-100"
        }`
      }
    >
      {label}
    </NavLink>
  );
}
