import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { FileText, Wrench, CreditCard } from "lucide-react";
import Navbar from "../components/layout/Navbar";
import BentoCard from "../components/ui/BentoCard";
import StatusBadge from "../components/ui/StatusBadge";
import StepTimeline from "../components/ui/StepTimeline";
import { apiGet } from "../lib/api";

const STATUS_TO_STEP = {
  submitted: 0,
  under_review: 2,
  approved: 3,
  rejected: 2,
  paid: 4,
};

export default function ClaimDetail() {
  const { id } = useParams();
  const [claim, setClaim] = useState(null);
  const [evidence, setEvidence] = useState([]);
  const [assessments, setAssessments] = useState([]);
  const [payments, setPayments] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      try {
        const [allClaims, allEvidence, allAssessments, allPayments] =
          await Promise.all([
            apiGet("/claims/"),
            apiGet("/claim-evidence/"),
            apiGet("/damage-assessments/"),
            apiGet("/claim-payments/"),
          ]);

        const thisClaim = allClaims.find((c) => c.id === Number(id));
        setClaim(thisClaim);
        setEvidence(allEvidence.filter((e) => e.claim_id === Number(id)));
        setAssessments(allAssessments.filter((a) => a.claim_id === Number(id)));
        setPayments(allPayments.filter((p) => p.claim_id === Number(id)));
      } catch {
        setError("Couldn't load this claim.");
      }
    }
    loadData();
  }, [id]);

  if (error) return <p className="p-10 text-red-text">{error}</p>;
  if (!claim) return <p className="p-10 text-ink/50">Loading...</p>;

  const stepIndex =
    evidence.length > 0
      ? Math.max(1, STATUS_TO_STEP[claim.status] ?? 0)
      : (STATUS_TO_STEP[claim.status] ?? 0);

  return (
    <div className="min-h-screen">
      <Navbar />

      <main className="max-w-4xl mx-auto px-6 py-10">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="font-display text-3xl text-primary">
              Claim #{claim.id}
            </h1>
            <p className="text-sm text-ink/50 font-mono mt-1">
              Filed {claim.accident_date || claim.incident_date}
            </p>
          </div>
          <StatusBadge status={claim.status} />
        </div>

        <BentoCard className="mb-6">
          <StepTimeline currentIndex={stepIndex} />
        </BentoCard>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <BentoCard>
            <div className="flex items-center gap-2 mb-4">
              <FileText className="text-primary" size={18} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Evidence
              </h2>
            </div>

            {evidence.length === 0 ? (
              <p className="text-sm text-ink/50">No evidence uploaded yet.</p>
            ) : (
              <div className="space-y-2">
                {evidence.map((e) => (
                  <div
                    key={e.id}
                    className="border border-border rounded-xl px-3 py-2 text-sm"
                  >
                    {e.description}
                  </div>
                ))}
              </div>
            )}
          </BentoCard>

          <BentoCard>
            <div className="flex items-center gap-2 mb-4">
              <Wrench className="text-primary" size={18} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Assessment
              </h2>
            </div>

            {assessments.length === 0 ? (
              <p className="text-sm text-ink/50">Not yet assessed.</p>
            ) : (
              assessments.map((a) => (
                <div key={a.id} className="text-sm space-y-1">
                  <p>
                    Estimated:{" "}
                    <span className="font-mono">${a.estimated_cost}</span>
                  </p>
                  {a.approved_amount && (
                    <p>
                      Approved:{" "}
                      <span className="font-mono">${a.approved_amount}</span>
                    </p>
                  )}
                  {a.repair_shop && (
                    <p className="text-ink/50">{a.repair_shop}</p>
                  )}
                </div>
              ))
            )}
          </BentoCard>
        </div>

        {payments.length > 0 && (
          <BentoCard className="mt-6">
            <div className="flex items-center gap-2 mb-4">
              <CreditCard className="text-primary" size={18} />
              <h2 className="font-medium text-sm uppercase tracking-wide text-ink/60">
                Payout
              </h2>
            </div>
            {payments.map((p) => (
              <div key={p.id} className="flex items-center justify-between">
                <div>
                  <p className="font-display text-2xl">${p.amount}</p>
                  {p.payment_date && (
                    <p className="text-xs text-ink/50">{p.payment_date}</p>
                  )}
                </div>
                <StatusBadge status={p.status} />
              </div>
            ))}
          </BentoCard>
        )}
      </main>
    </div>
  );
}
