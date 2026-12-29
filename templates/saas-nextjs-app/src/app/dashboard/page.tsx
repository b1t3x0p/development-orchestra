const METRICS = [
  { label: 'Active Workspaces', value: '1,284' },
  { label: 'Monthly Recurring Revenue', value: '$48,920' },
  { label: 'API P95 Latency', value: '42 ms' },
];

export default function DashboardPage() {
  return (
    <main className="mx-auto max-w-6xl px-6 py-14">
      <h1 className="text-3xl font-semibold">Workspace Overview</h1>
      <section className="mt-8 grid gap-6 md:grid-cols-3">
        {METRICS.map((m) => (
          <div key={m.label} className="rounded-2xl border border-white/10 bg-[var(--color-card)] p-6">
            <p className="text-sm text-[var(--color-muted)]">{m.label}</p>
            <p className="mt-2 text-3xl font-semibold">{m.value}</p>
          </div>
        ))}
      </section>
    </main>
  );
}
