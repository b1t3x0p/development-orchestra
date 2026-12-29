---
name: codebase-and-api-recovery
description: >-
  Use this skill when reverse-engineering an unfamiliar codebase, mapping module
  dependencies, extracting architecture diagrams, or characterizing legacy code
  before refactoring.
---

# Codebase & Architecture Recovery

> **Category:** `reverse-engineering` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `Graphify-Labs/graphify`, `wshobson/reverse-engineering`, `addyosmani/source-driven-development`

## Activation Conditions

Activate during `/analyze-codebase` or `/reverse-engineer` when onboarding onto an unfamiliar repository, binary, or legacy service.

## Tool Requirements

- `read_file`, `run_command (rg)`, `run_command (find)`, `run_command` (optional: `graphify`, `ghidra-mcp`, `serena`)

## Step-by-Step Methodology

1. **Surface Inventory:** Inspect manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `Dockerfile`), entry points, and config schemas.
2. **Dependency & Call Graph:** Trace request entry points -> controllers -> domain services -> repositories -> external integrations. Flag circular dependencies and god modules.
3. **API & Protocol Extraction:** Document every route, auth middleware, DTO, queue topic, and external webhook/SDK call with exact `file:line` citations.
4. **Characterization Before Refactor:** For legacy code lacking tests, write characterization tests locking current input/output behavior before any structural edit.
5. **Synthesis:** Emit `CODEBASE_INTELLIGENCE.md` with Mermaid `flowchart` + `erDiagram` + tech-debt risk table.

## Output Expectations

Deliver `CODEBASE_INTELLIGENCE.md` citing verified file paths and line numbers for every architectural fact.

## Safety Rules

- Operate only on authorized repositories/binaries. Mark any inferred behavior clearly as `[INFERRED]` vs `[OBSERVED]`.
