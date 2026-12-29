# MCP & Tool Integrations Catalog

> **Security Rule:** Never commit real API keys, tokens, or database URIs to Git. Always use environment variables (`${VAR}`) in local `~/.gemini/config/mcp_config.json` or `.env` (gitignored).

| Category | Tool / MCP Server | Repository / Source | License | Used By Agents | Config Pattern |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **File & Shell** | Built-in Antigravity tools + `@modelcontextprotocol/server-filesystem` | `modelcontextprotocol/servers` | MIT | All agents | `npx -y @modelcontextprotocol/server-filesystem` |
| **Git & GitHub** | `git` CLI + GitHub MCP | `github/github-mcp-server` / `modelcontextprotocol/servers` | MIT | `@release-manager`, `@devops-engineer`, `@code-reviewer` | `${GITHUB_PERSONAL_ACCESS_TOKEN}` |
| **Browser & Chrome DevTools** | `chrome-devtools-plugin` (installed) | `ChromeDevTools/chrome-devtools-mcp` | Apache-2.0 / BSD-3-Clause | `@website-reverse-engineer`, `@web-performance-specialist`, `@accessibility-expert` | Active plugin in Antigravity |
| **Playwright E2E** | `@playwright/mcp` + `playwright` CLI | `microsoft/playwright-mcp` | Apache-2.0 | `@playwright-specialist`, `@e2e-tester`, `@website-reverse-engineer` | `npx -y @playwright/mcp@latest` |
| **Documentation Search** | Context7 MCP | `upstash/context7` | MIT | `@solution-architect`, `@frontend-developer`, `@backend-developer` | `npx -y @upstash/context7-mcp@latest` |
| **Database Inspection** | Postgres MCP Pro + Supabase MCP | `crystaldba/postgres-mcp` / Supabase | MIT | `@database-architect`, `@postgresql-specialist`, `@database-performance-engineer` | `uvx postgres-mcp` (`${DATABASE_URI}`) |
| **Static & Security Analysis** | Semgrep MCP + Trivy + Gitleaks + `cybersecurity-skills` | `semgrep/mcp`, `aquasecurity/trivy`, `gitleaks/gitleaks` | MIT / Apache-2.0 | `@security-auditor`, `@secrets-auditor`, `@dependency-security-auditor` | `uvx semgrep-mcp` / CLI scanners |
| **Reverse Engineering** | `website_recon.py` + Ghidra MCP + Graphify | `bethington/ghidra-mcp`, `Graphify-Labs/graphify` | Apache-2.0 / MIT | `@website-reverse-engineer`, `@binary-analysis-specialist`, `@architecture-discovery-engineer` | `python3 tools/website_recon.py` / Ghidra bridge |
| **Containers & Cloud** | Docker CLI + Kubernetes MCP + Firebase MCP | `docker/mcp-gateway`, `Flux159/mcp-server-kubernetes` | MIT | `@docker-specialist`, `@kubernetes-engineer`, `@devops-engineer` | `docker` CLI / `npx firebase-tools mcp` |
| **Design & Prototyping** | StitchMCP + `ui-ux-pro-max` | Google Stitch / `nextlevelbuilder/ui-ux-pro-max-skill` | MIT | `@ui-ux-designer`, `@design-system-engineer` | `${STITCH_API_KEY}` |
| **Orchestra Native MCP** | `mcp/orchestra_mcp.py` | Development Orchestra (custom stdio MCP) | MIT | All agents | `python3 mcp/orchestra_mcp.py` |
