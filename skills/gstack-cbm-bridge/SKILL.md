---
name: gstack-cbm-bridge
description: CBM codebase knowledge graph to MemPalace bridge. Automates entity extraction, degree centrality weighting, and cross-system linking. Use when syncing code changes to agent memory or linking code entities to documentation and pitfalls.
compatibility: requires cbm, mempalace-mcp, python-3.13
metadata:
  version: "1.0.0"
  team: gstack
license: MIT
---

# CBM-MemPalace Bridge

Syncs CBM AST entities to MemPalace KG with degree centrality weighting and cross-system linking.

## Scripts

scripts/cbm_kg_bridge.py — Extract CBM entities and write to MemPalace KG. Modes: --dry-run, --write, --incremental, --link-docs, --link-pitfalls.

scripts/cbm_detect_changes.py — PreToolUse Hook. Watches Write/Edit tool calls, runs CBM detect_changes on current repo, outputs affected symbols and risk levels. Timeout 5s, exit 0 always.

scripts/cbm_entity_sync.py — PostToolUse Hook. Watches git commit operations, triggers incremental CBM re-index and KG bridge sync. Timeout 30s, exit 0 always.
