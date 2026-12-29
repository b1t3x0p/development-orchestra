---
name: owasp-and-secrets-gate
description: >-
  Use this skill during /security-audit, pre-commit, or pre-release gates to
  check OWASP Top 10, dependency CVEs, hardcoded secrets, auth/authz, and
  security headers.
---

# OWASP & Secrets Security Gate

> **Category:** `security` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `mukul975/Anthropic-Cybersecurity-Skills`, `addyosmani/security-and-hardening`, `gitleaks`, `semgrep`, `trivy`

## Activation Conditions

Activate on `/security-audit`, before pushing to GitHub, and before every production release.

## Tool Requirements

- `run_command`, `run_command (rg)`, `read_file` (optional tools: `gitleaks`, `semgrep`, `trivy`, `npm audit`, `pip-audit`)

## Step-by-Step Methodology

1. **Secrets & Config Hygiene:**
   - Scan staged/repo files and `.gitignore` for API keys (`AKIA`, `ghp_`, `sbp_`, `sk-`, `AIza`, private PEM blocks), `.env` files, and machine-local paths.
2. **Dependency & Supply-Chain Scan:**
   - Run language audit (`npm audit`, `pip-audit`, `trivy fs`) and check lockfile integrity.
3. **OWASP Top 10 & API Top 10 Review:**
   - A01 Broken Access Control (IDOR/BOLA, missing role checks, permissive CORS `*` with credentials)
   - A02 Cryptographic Failures (weak hashing, hardcoded JWT secrets, HTTP endpoints)
   - A03 Injection (raw SQL string interpolation, command injection, XSS `dangerouslySetInnerHTML`, SSRF)
   - A05 Security Misconfiguration (missing `CSP`, `HSTS`, `X-Content-Type-Options`, verbose stack traces in prod)
4. **Severity Classification:** Classify findings as `CRITICAL` (release blocker), `HIGH` (blocker), `MEDIUM`, or `LOW` with exact `file:line` and remediation.

## Output Expectations

Deliver `SECURITY_AUDIT_REPORT.md` with redaction-safe findings, scan outputs, and `PASS` / `BLOCKED` verdict.

## Safety Rules

- Only test owned or explicitly authorized targets. Never print raw secret values in audit reports.
