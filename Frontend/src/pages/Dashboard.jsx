import { useEffect, useState } from "react";
import { Car, ShieldCheck } from "lucide-react";
import BentoCard from "../components/ui/BentoCard";
import StatusBadge from "../components/ui/StatusBadge";
import Navbar from "../components/layout/Navbar";
import { apiGet } from "../lib/api";
import { Link } from "react-router-dom";

export default function Dashboard() {
  const [vehicles, setVehicles] = useState([]);
  const [policies, setPolicies] = useState([]);
  const [claims, setClaims] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      try {
        const [v, p, c] = await Promise.all([
          apiGet("/vehicles/"),
          apiGet("/policies/"),
          apiGet("/claims/"),
        ]);
        setVehicles(v);
        setPolicies(p);
        setClaims(c);
      } catch {
        setError("Couldn't load your data. Try refreshing.");
      }
    }
    loadData();
  }, []);

  const activePolicy = policies.find((p) => p.status === "active");
  const recentClaim = claims[claims.length - 1];

  return (
    <div className="min-h-screen">
      <Navbar />

      <main className="max-w-5xl mx-auto px-6 py-10">
        <h1 className="font-display text-3xl text-primary mb-8">
          Good to see you 👋
        </h1>

        {error && (
          <p className="text-sm text-red-text bg-red rounded-xl px-4 py-2 mb-6">
            {error}
          </p>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <BentoCard>
            <div className="flex items-center gap-2 mb-4">
              <Car className="text-primary" size={20} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Vehicles
              </h2>
            </div>

            {vehicles.length === 0 ? (
              <p className="text-sm text-ink/50">No vehicles on file yet.</p>
            ) : (
              <div className="space-y-3">
                {vehicles.map((v) => (
                  <div
                    key={v.id}
                    className="border border-border rounded-2xl px-4 py-3"
                  >
                    <p className="font-medium">
                      {v.year} {v.brand} {v.model}
                    </p>
                    <p className="text-xs text-ink/50 font-mono">
                      {v.registration_number}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </BentoCard>

          <BentoCard>
            <div className="flex items-center gap-2 mb-4">
              <ShieldCheck className="text-primary" size={20} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Active policy
              </h2>
            </div>

            {!activePolicy ? (
              <p className="text-sm text-ink/50">No active policy.</p>
            ) : (
              <div>
                <p className="font-mono text-xs text-ink/50 mb-1">
                  {activePolicy.policy_number}
                </p>
                <p className="font-display text-xl mb-2">
                  ${activePolicy.premium_amount}/yr
                </p>
                <StatusBadge status={activePolicy.status} />
              </div>
            )}
          </BentoCard>
        </div>

        {recentClaim && (
          <Link to={`/claims/${recentClaim.id}`}>
            <BentoCard className="mt-6 hover:shadow-lg transition-shadow cursor-pointer">
              <div className="flex items-center justify-between mb-2">
                <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                  Recent claim #{recentClaim.id}
                </h2>
                <StatusBadge status={recentClaim.status} />
              </div>
              <p className="text-sm text-ink/70">
                {recentClaim.description || recentClaim.location}
              </p>
            </BentoCard>
          </Link>
        )}
      </main>
    </div>
  );
}
