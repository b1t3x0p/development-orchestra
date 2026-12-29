# Contributing to Development Orchestra

Contributions are welcome! Follow these principles before opening a Pull Request:

1. **Reuse Open Source First:** Search `skills/REGISTRY.json` (`python3 tools/skill_registry.py <query>`) and `sources/open-source-registry.md` before adding a new skill or agent.
2. **Preserve Attribution:** Adapted components must cite the upstream repository URL, original author, and license (MIT / Apache-2.0 / BSD-3-Clause preferred).
3. **Antigravity Format Compliance:**
   - Agents: valid YAML frontmatter (`name`, `description`, `model`, `tools`, `subagent: true`)
   - Skills: `SKILL.md` with `name`, `description`, activation conditions, methodology, tools, examples, safety rules
   - Workflows: `description` frontmatter + explicit handoff steps
4. **Verify Before Opening PR:**
   ```bash
   python3 tests/verify_orchestra.py
   bash scripts/security-scan.sh
   ```
5. **Never Commit Secrets:** Never include `.env`, API keys, tokens, or machine-local paths (`/home/<user>`).
