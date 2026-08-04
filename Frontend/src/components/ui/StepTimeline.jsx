import { Check } from "lucide-react";

const STEPS = [
  { key: "submitted", label: "Filed" },
  { key: "evidence", label: "Evidence" },
  { key: "under_review", label: "Investigation" },
  { key: "approved", label: "Assessed" },
  { key: "paid", label: "Payout" },
];

export default function StepTimeline({ currentIndex }) {
  return (
    <div className="flex items-center">
      {STEPS.map((step, i) => {
        const done = i < currentIndex;
        const active = i === currentIndex;

        return (
          <div
            key={step.key}
            className="flex items-center flex-1 last:flex-none"
          >
            <div className="flex flex-col items-center gap-1.5">
              <div
                className={`w-8 h-8 rounded-full flex items-center justify-center text-xs font-medium
                  ${done ? "bg-primary text-white" : active ? "bg-amber text-amber-text" : "bg-border text-ink/40"}`}
              >
                {done ? <Check size={14} /> : i + 1}
              </div>
              <span
                className={`text-xs ${active ? "text-ink font-medium" : "text-ink/50"}`}
              >
                {step.label}
              </span>
            </div>

            {i < STEPS.length - 1 && (
              <div
                className={`h-0.5 flex-1 mx-2 ${done ? "bg-primary" : "bg-border"}`}
              />
            )}
          </div>
        );
      })}
    </div>
  );
}
