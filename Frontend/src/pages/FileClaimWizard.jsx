import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { Car, Calendar, FileText, Check } from "lucide-react";
import Navbar from "../components/layout/Navbar";
import BentoCard from "../components/ui/BentoCard";
import Button from "../components/ui/Button";
import { apiGet, apiPost } from "../lib/api";

const STEPS = ["Vehicle", "Incident", "Evidence", "Review"];

export default function FileClaimWizard() {
  const navigate = useNavigate();
  const [step, setStep] = useState(0);
  const [vehicles, setVehicles] = useState([]);
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [policies, setPolicies] = useState([]);

  const [form, setForm] = useState({
    vehicleId: "",
    policyId: "",
    accidentDate: "",
    location: "",
    description: "",
    evidenceDescriptions: [""],
  });

  useEffect(() => {
    async function loadVehicles() {
      try {
        const [v, p] = await Promise.all([
          apiGet("/vehicles/"),
          apiGet("/policies/"),
        ]);
        setVehicles(v);
        setPolicies(p);
      } catch {
        setError("Couldn't load your vehicles.");
      }
    }
    loadVehicles();
  }, []);

  function updateField(key, value) {
    setForm((f) => ({ ...f, [key]: value }));
  }

  function canProceed() {
    if (step === 0) return !!form.vehicleId;
    if (step === 1) return form.accidentDate && form.location;
    return true;
  }

  async function handleSubmit() {
    setSubmitting(true);
    setError("");

    try {
      const matchingPolicy = policies.find(
        (p) => p.vehicle_id === Number(form.vehicleId),
      );

      if (!matchingPolicy) {
        setError("No active policy found for this vehicle.");
        setSubmitting(false);
        return;
      }

      const newClaim = await apiPost("/claims/", {
        policy_id: matchingPolicy.id,
        customer_id: matchingPolicy.customer_id,
        accident_date: form.accidentDate,
        location: form.location,
        description: form.description || null,
      });

      const evidenceItems = form.evidenceDescriptions.filter(
        (d) => d.trim() !== "",
      );
      for (const desc of evidenceItems) {
        await apiPost("/claim-evidence/", {
          claim_id: newClaim.id,
          description: desc,
        });
      }

      navigate(`/claims/${newClaim.id}`);
    } catch {
      setError("Something went wrong submitting your claim.");
      setSubmitting(false);
    }
  }

  const selectedVehicle = vehicles.find((v) => v.id === Number(form.vehicleId));

  return (
    <div className="min-h-screen">
      <Navbar />

      <main className="max-w-2xl mx-auto px-6 py-10">
        <h1 className="font-display text-3xl text-primary mb-2">
          File a claim
        </h1>
        <p className="text-sm text-ink/60 mb-8">
          We'll walk you through it, step by step.
        </p>

        <div className="flex items-center gap-2 mb-8">
          {STEPS.map((label, i) => (
            <div key={label} className="flex-1">
              <div
                className={`h-1 rounded-full mb-2 ${i <= step ? "bg-primary" : "bg-border"}`}
              />
              <span
                className={`text-xs ${i === step ? "text-ink font-medium" : "text-ink/40"}`}
              >
                {label}
              </span>
            </div>
          ))}
        </div>

        {error && (
          <p className="text-sm text-red-text bg-red rounded-xl px-4 py-2 mb-6">
            {error}
          </p>
        )}

        <BentoCard>
          {step === 0 && (
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Car className="text-primary" size={18} />
                <h2 className="font-medium">Which vehicle was involved?</h2>
              </div>

              {vehicles.length === 0 ? (
                <p className="text-sm text-ink/50">
                  No vehicles found on your account.
                </p>
              ) : (
                <div className="space-y-2">
                  {vehicles.map((v) => (
                    <button
                      key={v.id}
                      onClick={() => updateField("vehicleId", String(v.id))}
                      className={`w-full text-left border rounded-2xl px-4 py-3 transition-colors
                        ${form.vehicleId === String(v.id) ? "border-primary bg-primary/5" : "border-border"}`}
                    >
                      <p className="font-medium">
                        {v.year} {v.brand} {v.model}
                      </p>
                      <p className="text-xs text-ink/50 font-mono">
                        {v.registration_number}
                      </p>
                    </button>
                  ))}
                </div>
              )}
            </div>
          )}

          {step === 1 && (
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Calendar className="text-primary" size={18} />
                <h2 className="font-medium">Tell us what happened</h2>
              </div>

              <div className="space-y-4">
                <div>
                  <label className="text-sm font-medium block mb-1">
                    Date of incident
                  </label>
                  <input
                    type="date"
                    value={form.accidentDate}
                    onChange={(e) =>
                      updateField("accidentDate", e.target.value)
                    }
                    className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
                  />
                </div>

                <div>
                  <label className="text-sm font-medium block mb-1">
                    Location
                  </label>
                  <input
                    type="text"
                    value={form.location}
                    onChange={(e) => updateField("location", e.target.value)}
                    placeholder="e.g. Krakowska St, Chrzanów"
                    className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
                  />
                </div>

                <div>
                  <label className="text-sm font-medium block mb-1">
                    What happened?
                  </label>
                  <textarea
                    value={form.description}
                    onChange={(e) => updateField("description", e.target.value)}
                    rows={3}
                    className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
                  />
                </div>
              </div>
            </div>
          )}

          {step === 2 && (
            <div>
              <div className="flex items-center gap-2 mb-4">
                <FileText className="text-primary" size={18} />
                <h2 className="font-medium">Add evidence</h2>
              </div>
              <p className="text-xs text-ink/50 mb-4">
                Describe each photo or document you have. File upload isn't
                wired up yet — just add a short description for now.
              </p>

              <div className="space-y-2">
                {form.evidenceDescriptions.map((desc, i) => (
                  <input
                    key={i}
                    type="text"
                    value={desc}
                    placeholder="e.g. Photo of front bumper damage"
                    onChange={(e) => {
                      const updated = [...form.evidenceDescriptions];
                      updated[i] = e.target.value;
                      updateField("evidenceDescriptions", updated);
                    }}
                    className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
                  />
                ))}
              </div>

              <button
                onClick={() =>
                  updateField("evidenceDescriptions", [
                    ...form.evidenceDescriptions,
                    "",
                  ])
                }
                className="text-sm text-primary font-medium mt-3"
              >
                + Add another
              </button>
            </div>
          )}

          {step === 3 && (
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Check className="text-primary" size={18} />
                <h2 className="font-medium">Review & submit</h2>
              </div>

              <div className="space-y-3 text-sm">
                <div className="flex justify-between border-b border-border pb-2">
                  <span className="text-ink/50">Vehicle</span>
                  <span>
                    {selectedVehicle
                      ? `${selectedVehicle.year} ${selectedVehicle.brand} ${selectedVehicle.model}`
                      : "—"}
                  </span>
                </div>
                <div className="flex justify-between border-b border-border pb-2">
                  <span className="text-ink/50">Date</span>
                  <span>{form.accidentDate}</span>
                </div>
                <div className="flex justify-between border-b border-border pb-2">
                  <span className="text-ink/50">Location</span>
                  <span>{form.location}</span>
                </div>
                <div className="flex justify-between border-b border-border pb-2">
                  <span className="text-ink/50">Evidence items</span>
                  <span>
                    {form.evidenceDescriptions.filter((d) => d.trim()).length}
                  </span>
                </div>
              </div>
            </div>
          )}
        </BentoCard>

        <div className="flex justify-between mt-6">
          <Button
            variant="ghost"
            onClick={() => setStep((s) => Math.max(0, s - 1))}
            disabled={step === 0}
          >
            Back
          </Button>

          {step < STEPS.length - 1 ? (
            <Button
              onClick={() => setStep((s) => s + 1)}
              disabled={!canProceed()}
            >
              Continue
            </Button>
          ) : (
            <Button onClick={handleSubmit} disabled={submitting}>
              {submitting ? "Submitting..." : "Submit claim"}
            </Button>
          )}
        </div>
      </main>
    </div>
  );
}
