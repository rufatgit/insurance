import { useEffect, useState } from "react";
import { Search } from "lucide-react";
import Navbar from "../components/layout/Navbar";
import BentoCard from "../components/ui/BentoCard";
import StatusBadge from "../components/ui/StatusBadge";
import { apiGet, apiPost } from "../lib/api";
import { useAuth } from "../lib/useAuth";

export default function AdminDashboard() {
  const [claims, setClaims] = useState([]);
  const [employees, setEmployees] = useState([]);
  const [selectedClaim, setSelectedClaim] = useState(null);
  const [investigations, setInvestigations] = useState([]);
  const [error, setError] = useState("");
  const { user } = useAuth();

  const [form, setForm] = useState({
    faultPercentage: "",
    decision: "",
    notes: "",
  });

  useEffect(() => {
    loadClaims();
  }, []);

  async function loadClaims() {
    try {
      const [c, e, i] = await Promise.all([
        apiGet("/claims/"),
        apiGet("/employees/"),
        apiGet("/investigations/"),
      ]);
      setClaims(c);
      setEmployees(e);
      setInvestigations(i);
    } catch {
      setError("Couldn't load claims.");
    }
  }

  function investigationFor(claimId) {
    return investigations.find((inv) => inv.claim_id === claimId);
  }

  async function submitInvestigation() {
    const myEmployee = employees.find((e) => e.user_id === user?.id);
    if (!selectedClaim || !myEmployee) {
      setError("Your account isn't linked to an employee profile.");
      return;
    }

    try {
      await apiPost("/investigations/", {
        claim_id: selectedClaim.id,
        employee_id: myEmployee.id,
        fault_percentage: Number(form.faultPercentage),
        decision: form.decision,
        notes: form.notes || null,
      });
      setForm({ faultPercentage: "", decision: "", notes: "" });
      setSelectedClaim(null);
      loadClaims();
    } catch {
      setError("Couldn't save the investigation.");
    }
  }

  return (
    <div className="min-h-screen">
      <Navbar />

      <main className="max-w-5xl mx-auto px-6 py-10">
        <h1 className="font-display text-3xl text-primary mb-2">
          Claims queue
        </h1>
        <p className="text-sm text-ink/60 mb-8">
          Review open claims and record investigation decisions.
        </p>

        {error && (
          <p className="text-sm text-red-text bg-red rounded-xl px-4 py-2 mb-6">
            {error}
          </p>
        )}

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="md:col-span-2 space-y-3">
            {claims.map((claim) => {
              const inv = investigationFor(claim.id);
              return (
                <BentoCard
                  key={claim.id}
                  className={`cursor-pointer transition-shadow hover:shadow-lg ${selectedClaim?.id === claim.id ? "border-primary" : ""}`}
                >
                  <div
                    onClick={() => setSelectedClaim(claim)}
                    className="flex items-center justify-between"
                  >
                    <div>
                      <p className="font-medium">Claim #{claim.id}</p>
                      <p className="text-xs text-ink/50">{claim.location}</p>
                    </div>
                    <div className="flex items-center gap-3">
                      {inv && (
                        <span className="text-xs text-ink/40 font-mono">
                          Investigated
                        </span>
                      )}
                      <StatusBadge status={claim.status} />
                    </div>
                  </div>
                </BentoCard>
              );
            })}
          </div>

          <BentoCard>
            <div className="flex items-center gap-2 mb-4">
              <Search className="text-primary" size={18} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Investigate
              </h2>
            </div>

            {!selectedClaim ? (
              <p className="text-sm text-ink/50">Select a claim to begin.</p>
            ) : (
              <div className="space-y-3">
                <p className="text-sm font-medium">Claim #{selectedClaim.id}</p>

                <div>
                  <label className="text-xs font-medium block mb-1">
                    Fault % (customer)
                  </label>
                  <input
                    type="number"
                    min="0"
                    max="100"
                    value={form.faultPercentage}
                    onChange={(e) =>
                      setForm((f) => ({
                        ...f,
                        faultPercentage: e.target.value,
                      }))
                    }
                    className="w-full px-3 py-2 rounded-xl border border-border text-sm bg-bg"
                  />
                </div>

                <div>
                  <label className="text-xs font-medium block mb-1">
                    Decision
                  </label>
                  <select
                    value={form.decision}
                    onChange={(e) =>
                      setForm((f) => ({ ...f, decision: e.target.value }))
                    }
                    className="w-full px-3 py-2 rounded-xl border border-border text-sm bg-bg"
                  >
                    <option value="">Select...</option>
                    <option value="approved">Approved</option>
                    <option value="rejected">Rejected</option>
                  </select>
                </div>

                <div>
                  <label className="text-xs font-medium block mb-1">
                    Notes
                  </label>
                  <textarea
                    value={form.notes}
                    onChange={(e) =>
                      setForm((f) => ({ ...f, notes: e.target.value }))
                    }
                    rows={3}
                    className="w-full px-3 py-2 rounded-xl border border-border text-sm bg-bg"
                  />
                </div>

                <button
                  onClick={submitInvestigation}
                  disabled={!form.faultPercentage || !form.decision}
                  className="w-full bg-primary text-white rounded-xl py-2 text-sm font-medium disabled:opacity-50"
                >
                  Save investigation
                </button>
              </div>
            )}
          </BentoCard>
        </div>
      </main>
    </div>
  );
}
