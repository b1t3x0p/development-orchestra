'use client';

import { useState } from 'react';

const PLANS = [
  { name: 'Starter', monthly: 19, annual: 15, cta: 'Start Trial', features: ['Up to 3 team seats', '10k monthly events', 'Email support'] },
  { name: 'Scale', monthly: 79, annual: 64, cta: 'Upgrade to Scale', features: ['Unlimited seats', '1M monthly events', 'SSO & audit logs'] },
];

export default function HomePage() {
  const [annual, setAnnual] = useState(true);

  return (
    <main className="mx-auto max-w-6xl px-6 py-20">
      <section className="max-w-3xl">
        <p className="text-xs uppercase tracking-[0.2em] text-[var(--color-accent)]">SaaS Platform Starter</p>
        <h1 className="mt-3 text-4xl font-semibold tracking-tight md:text-6xl">
          Launch {{PROJECT_TITLE}} faster with verified multi-tenant foundations.
        </h1>
        <p className="mt-4 text-lg text-[var(--color-muted)]">
          Pre-wired App Router layout, billing toggle, KPI workspace, and API health endpoint ready for Auth and PostgreSQL.
        </p>
      </section>

      <section id="pricing" className="mt-20">
        <div className="flex items-center justify-between gap-4">
          <h2 className="text-2xl font-semibold">Simple Plans</h2>
          <button
            type="button"
            onClick={() => setAnnual((v) => !v)}
            className="rounded-lg border border-white/15 bg-[var(--color-card)] px-4 py-2 text-sm"
          >
            Billing: {annual ? 'Annual (Save 20%)' : 'Monthly'}
          </button>
        </div>

        <div className="mt-8 grid gap-6 md:grid-cols-2">
          {PLANS.map((plan) => (
            <article key={plan.name} className="rounded-2xl border border-white/10 bg-[var(--color-card)] p-8">
              <h3 className="text-xl font-semibold">{plan.name}</h3>
              <p className="mt-2 text-4xl font-bold">
                ${annual ? plan.annual : plan.monthly}
                <span className="text-sm font-normal text-[var(--color-muted)]">/mo</span>
              </p>
              <ul className="mt-6 space-y-2 text-sm text-[var(--color-muted)]">
                {plan.features.map((f) => <li key={f}>• {f}</li>)}
              </ul>
              <a href="/dashboard" className="mt-8 inline-block rounded-lg bg-white px-5 py-2.5 text-sm font-medium text-slate-950">
                {plan.cta}
              </a>
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}
