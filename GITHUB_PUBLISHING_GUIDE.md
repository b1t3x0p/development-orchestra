# GitHub Publishing Guide

> **Policy:** Do NOT create a remote GitHub repository or push commits until the repository owner, repository name, and visibility (`public` vs `private`) are explicitly approved.

## Pre-Publish Checklist

1. Run the verification test suite:
   ```bash
   python3 tests/verify_orchestra.py
   ```
2. Run the security, secret, and hygiene scanner:
   ```bash
   bash scripts/security-scan.sh
   ```
3. Confirm `git status` shows no untracked `.env`, `dist/`, `.orchestra/`, or personal config files:
   ```bash
   git status
   ```
4. Verify git author configuration (`git config user.name` and `git config user.email`) before creating the initial commit.

## Publishing Commands (Run Only After Approval)

```bash
# Stage and commit locally
git add -A
git commit -m "feat: initialize Development Orchestra v1.0.0"

# Add your approved remote (example using SSH or HTTPS)
git remote add origin https://github.com/<APPROVED_OWNER>/<APPROVED_REPO_NAME>.git
git push -u origin main
```

If using GitHub CLI (`gh`) on another workstation:
```bash
gh repo create <APPROVED_OWNER>/<APPROVED_REPO_NAME> --public --source=. --remote=origin --push
# or --private for private visibility
```
