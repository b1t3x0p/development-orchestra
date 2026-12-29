---
name: database-schema-and-migrations
description: >-
  Use this skill when designing relational or NoSQL schemas, indexing strategies,
  PostgreSQL Row-Level Security, Redis caching, or zero-downtime migrations.
---

# Database Schema & Zero-Downtime Migrations

> **Category:** `database` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `wshobson/postgresql-table-design`, `crystaldba/postgres-mcp`

## Activation Conditions

Activate during `/database-design` or whenever modifying tables, collections, indexes, caching keys, or migration files.

## Tool Requirements

- `read_file`, `write_file`, `run_command`, Postgres MCP (when configured)

## Step-by-Step Methodology

1. **Conceptual -> Physical Modeling:** Normalize core entities to 3NF; use `uuid` or `bigint` PKs, explicit `NOT NULL`, `CHECK` constraints, `timestamptz` timestamps, and `ON DELETE` rules.
2. **Indexing & Query Patterns:** Index foreign keys, composite `(tenant_id, created_at DESC)` filters, and partial/GIN indexes only where queries prove need (`EXPLAIN ANALYZE`).
3. **Multi-Tenancy & RLS:** Enforce `tenant_id` scoping + PostgreSQL RLS policies for tenant-owned tables.
4. **Expand-and-Contract Migrations:**
   - Phase A (Expand): Add nullable columns/new tables; deploy backward-compatible code.
   - Phase B (Backfill): Idempotent batched backfill.
   - Phase C (Contract): Add `NOT NULL`/drop legacy columns in a subsequent release.
5. **Backup & Rollback:** Pair every `up` migration with a tested `down`/recovery plan.

## Output Expectations

Deliver `schema.sql` / ORM schema, Mermaid `erDiagram`, migration files, and index rationale.

## Safety Rules

- Never execute destructive `DROP TABLE` / `TRUNCATE` / unindexed full-table locks in production without a backup snapshot and migration window.
