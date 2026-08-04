import { useState } from "react";
import BentoCard from "../components/ui/BentoCard";
import Button from "../components/ui/Button";
import { Link } from "react-router-dom";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");

    const body = new URLSearchParams();
    body.append("username", email);
    body.append("password", password);

    try {
      const res = await fetch("http://localhost:8000/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
      });

      if (!res.ok) {
        setError("Incorrect email or password.");
        return;
      }

      const data = await res.json();
      localStorage.setItem("token", data.access_token);
      window.location.href = "/dashboard";
    } catch {
      setError("Couldn't reach the server. Is the backend running?");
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
          Welcome back
        </h1>
        <p className="text-sm text-ink/60 mb-6">
          Log in to manage your coverage
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="text-sm font-medium block mb-1">Email</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
            />
          </div>

          <div>
            <label className="text-sm font-medium block mb-1">Password</label>
            <input
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-2.5 rounded-xl border border-border focus:outline-2 focus:outline-primary bg-bg"
            />
          </div>

          {error && (
            <p className="text-sm text-red-text bg-red rounded-xl px-3 py-2">
              {error}
            </p>
          )}

          <Button type="submit" className="w-full">
            Log in
          </Button>
        </form>

        <p className="text-sm text-ink/60 text-center mt-5">
          New here?{" "}
          <Link to="/register" className="text-primary font-medium">
            Create an account
          </Link>
        </p>
      </BentoCard>
    </div>
  );
}
