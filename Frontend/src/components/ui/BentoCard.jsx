export default function BentoCard({ children, className = "" }) {
  return (
    <div
      className={`bg-surface rounded-3xl border border-border p-6 ${className}`}
      style={{ boxShadow: "0 10px 30px -10px rgba(15, 61, 62, 0.08)" }}
    >
      {children}
    </div>
  );
}
