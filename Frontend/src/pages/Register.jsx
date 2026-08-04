import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import BentoCard from "../components/ui/BentoCard";
import Button from "../components/ui/Button";
import { apiPost } from "../lib/api";

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    email: "",
    password: "",
    role: "customer",
  });
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  function updateField(key, value) {
    setForm((f) => ({ ...f, [key]: value }));
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    setSubmitting(true);

    try {
      await apiPost("/users/", form);

      const body = new URLSearchParams();
      body.append("username", form.email);
      body.append("password", form.password);

      const res = await fetch("http://localhost:8000/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
      });

      if (!res.ok) {
        navigate("/login");
        return;
      }

      const data = await res.json();
      localStorage.setItem("token", data.access_token);
      window.location.href = "/dashboard";
    } catch {
      setError(
        "Couldn't create your account. That email may already be taken.",
      );
      setSubmitting(false);
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center px-4 relative overflow-hidden">
      <div
        className="absolute -top-40 -right-40 w-96 h-96 rounded-full opacity-20 blur-3xl"
        style={{ background: "radial-gradient(circle, #1C5C5D, transparent)" }}
      />

      <BentoCard className="w-full max-w-sm relative z-10">
        <h1 className="font-display text-3xl mb-1 text-primary">
          Create your account
        </h1>
        <p className="text-sm text-ink/60 mb-6">
          Get covered in a couple of minutes
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-sm font-medium block mb-1">Email</label>
            <input
              type="email"
              required
              value={form.email}
              onChange={(e) => updateField("email", e.target.value)}
              className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
            />
          </div>

          <div>
            <label className="text-sm font-medium block mb-1">Password</label>
            <input
              type="password"
              required
              minLength={6}
              value={form.password}
              onChange={(e) => updateField("password", e.target.value)}
              className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
            />
          </div>

          <div>
            <label className="text-sm font-medium block mb-1">I am a</label>
            <select
              value={form.role}
              onChange={(e) => updateField("role", e.target.value)}
              className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
            >
              <option value="customer">Customer</option>
              <option value="employee">Employee</option>
            </select>
          </div>

          {error && (
            <p className="text-sm text-red-text bg-red rounded-xl px-3 py-2">
              {error}
            </p>
          )}

          <Button type="submit" className="w-full" disabled={submitting}>
            {submitting ? "Creating account..." : "Create account"}
          </Button>
        </form>

        <p className="text-sm text-ink/60 text-center mt-5">
          Already have an account?{" "}
          <Link to="/login" className="text-primary font-medium">
            Log in
          </Link>
        </p>
      </BentoCard>
    </div>
  );
}
