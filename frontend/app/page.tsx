"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api } from "@/lib/api";

export default function Home() {
  const [status, setStatus] = useState<"checking" | "online" | "offline">(
    "checking"
  );

  useEffect(() => {
    api
      .get("/health")
      .then(() => setStatus("online"))
      .catch(() => setStatus("offline"));
  }, []);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center px-6">
      <div className="glass-panel max-w-lg w-full p-8 text-center">
        <h1 className="text-3xl font-semibold tracking-tight mb-2">
          CommunityIQ AI
        </h1>
        <p className="text-white/60 mb-6">
          Decision Intelligence Platform for Smarter Communities
        </p>

        <div className="flex items-center justify-center gap-2 text-sm">
          <span
            className={`h-2 w-2 rounded-full ${
              status === "online"
                ? "bg-emerald-400"
                : status === "offline"
                ? "bg-red-400"
                : "bg-yellow-400 animate-pulse"
            }`}
          />
          <span className="text-white/70">
            Backend:{" "}
            {status === "checking"
              ? "checking..."
              : status === "online"
              ? "connected"
              : "not reachable (start the FastAPI server)"}
          </span>
        </div>

        <div className="mt-8 flex items-center justify-center gap-3">
          <Link
            href="/login"
            className="text-sm rounded-md border border-white/10 px-4 py-2 hover:bg-white/5 transition-colors"
          >
            Log in
          </Link>
          <Link
            href="/signup"
            className="text-sm rounded-md bg-accent hover:bg-accent/90 px-4 py-2 transition-colors"
          >
            Sign up
          </Link>
        </div>

        <p className="mt-8 text-xs text-white/30">
          Module 2 — Authentication (JWT + roles)
        </p>
      </div>
    </main>
  );
}
