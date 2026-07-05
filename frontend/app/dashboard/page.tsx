"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";

export default function DashboardPage() {
  const { user, loading, logout } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading && !user) {
      router.push("/login");
    }
  }, [loading, user, router]);

  if (loading || !user) {
    return (
      <main className="flex min-h-screen items-center justify-center">
        <p className="text-white/50 text-sm">Loading...</p>
      </main>
    );
  }

  return (
    <main className="min-h-screen px-6 py-10">
      <div className="glass-panel max-w-3xl mx-auto p-8">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h1 className="text-2xl font-semibold">Welcome, {user.name}</h1>
            <p className="text-white/50 text-sm capitalize">
              {user.role.replace("_", " ")}
            </p>
          </div>
          <button
            onClick={logout}
            className="text-sm text-white/60 hover:text-white border border-white/10 rounded-md px-3 py-1.5"
          >
            Log out
          </button>
        </div>
        <p className="text-white/40 text-sm">
          Module 3 (Dashboard core) will populate this page with real KPI
          cards and charts.
        </p>
      </div>
    </main>
  );
}
