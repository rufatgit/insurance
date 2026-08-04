import { Link } from "react-router-dom";
import { ShieldCheck, LogOut } from "lucide-react";
import { useAuth } from "../../lib/useAuth";
import { logout } from "../../lib/auth";

export default function Navbar() {
  const { user } = useAuth();
  const isStaff = user?.role === "employee" || user?.role === "admin";

  return (
    <nav className="flex items-center justify-between px-8 py-4 bg-surface border-b border-border">
      <div className="flex items-center gap-2">
        <ShieldCheck className="text-primary" size={22} />
        <span className="font-display text-lg text-primary">CoverPath</span>
      </div>

      <div className="flex items-center gap-6 text-sm font-medium">
        <Link to="/dashboard" className="text-ink hover:text-primary">
          Dashboard
        </Link>
        <Link to="/claims/new" className="text-ink hover:text-primary">
          File a claim
        </Link>
        {isStaff && (
          <Link to="/admin" className="text-ink hover:text-primary">
            Claims queue
          </Link>
        )}
      </div>

      <div className="flex items-center gap-3">
        <span className="text-sm text-ink/70">{user?.email}</span>
        <button onClick={logout} className="text-ink/50 hover:text-red-text">
          <LogOut size={16} />
        </button>
      </div>
    </nav>
  );
}
