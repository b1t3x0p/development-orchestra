import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: '{{PROJECT_TITLE}}',
  description: 'Full-stack SaaS starter built with Next.js App Router and Tailwind CSS.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-[var(--color-bg)] text-[var(--color-ink)] antialiased">
        <header className="border-b border-white/10">
          <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4" aria-label="Main navigation">
            <a href="/" className="font-semibold tracking-tight">{{PROJECT_TITLE}}</a>
            <div className="flex items-center gap-6 text-sm text-[var(--color-muted)]">
              <a href="/#pricing" className="hover:text-white">Pricing</a>
              <a href="/dashboard" className="rounded-lg bg-[var(--color-accent)] px-3.5 py-1.5 font-medium text-slate-950">Dashboard</a>
            </div>
          </nav>
        </header>
        {children}
      </body>
    </html>
  );
}
