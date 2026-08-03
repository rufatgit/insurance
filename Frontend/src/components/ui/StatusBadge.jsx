const STYLES = {
  active: "bg-green text-green-text",
  approved: "bg-green text-green-text",
  paid: "bg-green text-green-text",
  pending: "bg-amber text-amber-text",
  submitted: "bg-amber text-amber-text",
  under_review: "bg-amber text-amber-text",
  rejected: "bg-red text-red-text",
  cancelled: "bg-red text-red-text",
  failed: "bg-red text-red-text",
};

export default function StatusBadge({ status }) {
  const style = STYLES[status] || "bg-border text-ink";
  const label = status?.replaceAll("_", " ");

  return (
    <span
      className={`inline-block px-3 py-1 rounded-full text-xs font-medium capitalize ${style}`}
    >
      {label}
    </span>
  );
}
