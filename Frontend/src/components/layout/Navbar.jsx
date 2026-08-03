import { Link } from "react-router-dom";
import { ShieldCheck } from "lucide-react";

export default function Navbar({ userEmail }) {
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
      </div>

      <div className="text-sm text-ink/70">{userEmail}</div>
    </nav>
  );
}
