#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "=== Development Orchestra Pre-Publish Security & Hygiene Scan ==="
FAIL=0

# 1. Check .gitignore presence
if [[ ! -f "$REPO_ROOT/.gitignore" ]]; then
  echo "[FAIL] Missing .gitignore"
  FAIL=1
else
  echo "[PASS] .gitignore present"
fi

# 2. Check for .env or private key files
FOUND_SENSITIVE=$(find "$REPO_ROOT" -maxdepth 4 \( -name ".env" -o -name ".env.*" -o -name "*.pem" -o -name "*.key" -o -name "id_rsa*" \) ! -name "*.example" ! -path "*/.git/*" || true)
if [[ -n "$FOUND_SENSITIVE" ]]; then
  echo "[FAIL] Sensitive files found:"
  echo "$FOUND_SENSITIVE"
  FAIL=1
else
  echo "[PASS] No .env or private key files in repository"
fi

# 3. Scan for common secret patterns (excluding this scanner and docs explaining patterns)
SECRET_REGEX='(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sbp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{35}|BEGIN (RSA|EC|OPENSSH|PRIVATE) KEY|AQ\.Ab[A-Za-z0-9_\-]{20,})'
SECRET_HITS=$(grep -rnE "$SECRET_REGEX" "$REPO_ROOT" --exclude-dir=.git --exclude-dir=dist --exclude="security-scan.sh" || true)
if [[ -n "$SECRET_HITS" ]]; then
  echo "[FAIL] Potential hardcoded secret patterns detected:"
  echo "$SECRET_HITS"
  FAIL=1
else
  echo "[PASS] No hardcoded API keys, tokens, or private keys detected"
fi

# 4. Scan for local machine user home paths leaked into tracked files
USER_HITS=$(grep -rnE '(/home/[a-zA-Z0-9._-]+|/Users/[a-zA-Z0-9._-]+)' "$REPO_ROOT" --exclude-dir=.git --exclude-dir=dist --exclude="security-scan.sh" --exclude="SETUP_REPORT.md" || true)
if [[ -n "$USER_HITS" ]]; then
  echo "[WARN] Machine-local home paths found:"
  echo "$USER_HITS"
  FAIL=1
else
  echo "[PASS] Zero machine-local /home/<user> or /Users/<user> paths leaked"
fi

# 5. License & attribution check
if [[ ! -f "$REPO_ROOT/LICENSE" || ! -f "$REPO_ROOT/sources/open-source-registry.md" ]]; then
  echo "[FAIL] Missing LICENSE or sources/open-source-registry.md"
  FAIL=1
else
  echo "[PASS] LICENSE and open-source attribution registry present"
fi

exit "$FAIL"
