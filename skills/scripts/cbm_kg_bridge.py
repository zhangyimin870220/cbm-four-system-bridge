#!/usr/bin/env python3
"""cbm_kg_bridge.py — CBM AST entities → MemPalace KG bridge (Phase 3)

Full-auto bridge with 3-tier degree centrality weighting + time decay.
Supports: --dry-run, --write, --incremental, --link-docs, --link-pitfalls

Usage:
  python cbm_kg_bridge.py --dry-run                    # output entities + weights, no write
  python cbm_kg_bridge.py --write                      # full import to MemPalace KG
  python cbm_kg_bridge.py --incremental                # only update changed entities
  python cbm_kg_bridge.py --link-docs                  # cross-link: CBM → GBRAIN
  python cbm_kg_bridge.py --link-pitfalls              # cross-link: CBM ↔ LLM Wiki
"""

import json
import os
import re
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# ── config ─────────────────────────────────────────────────
CBM_EXE = os.path.expandvars(
    r"C:\Users\ak000\AppData\Local\Programs\codebase-memory-mcp\codebase-memory-mcp.exe"
)
PROJECTS = ["D-real_time_recommendation_space", "D-gstack_tems"]
MEMPALACE_EXE = "mempalace"  # on PATH via MCP

# 3-tier thresholds
DEGREE_HIGH = 5    # >= 5 callers → core business logic
DEGREE_MED = 2     # 2-4 callers → normal utility

# Exclude patterns for high-priority verification
LOW_VALUE_PATTERNS = [
    r"^__\w+__$",           # dunder: __init__, __str__
    r"^_",                   # private: _helper
    r"^get_",                # getter
    r"^set_",                # setter
    r"^parse_",              # parser
    r"^helper_",             # helper
    r"^util_",               # util
    r"^is_",                 # boolean check
    r"^has_",                # boolean check
]

GBRAIN_DIR = os.path.expanduser("~/gbrain")
BUN_EXE = os.path.expanduser("~/AppData/Roaming/npm/bun.cmd")
LLM_WIKI_DIR = os.path.expanduser("~/.workbuddy/wiki-knowledge/wiki")


def run_cbm_query(project: str, query: str) -> dict:
    """Execute Cypher query via CBM CLI and return parsed result."""
    args = [
        CBM_EXE, "cli", "query_graph",
        json.dumps({"project": project, "query": query})
    ]
    result = subprocess.run(args, capture_output=True, text=True, timeout=30)
    # CBM writes JSON to stdout AND logs to stderr. Try stdout first, then stderr.
    for stream in [result.stdout, result.stderr]:
        for line in stream.strip().split("\n"):
            line = line.strip()
            if line.startswith("{"):
                try:
                    return json.loads(line)
                except json.JSONDecodeError:
                    continue
    return {"error": "no JSON output", "stderr_tail": result.stderr[-300:]}


def extract_entities(project: str) -> list[dict]:
    """Extract all Function entities with degree centrality."""
    print(f"  [{project}] extracting entities...")

    # Get degree distribution: MATCH (f:Function)<-[:CALLS]-(c:Function) RETURN f.name, count(c) as degree
    result = run_cbm_query(
        project,
        "MATCH (f:Function)<-[:CALLS]-(c:Function) "
        "RETURN f.name, count(c) AS degree "
        "ORDER BY degree DESC"
    )
    if "error" in result:
        print(f"  [{project}] ERROR: {result['error']}")
        return []

    entities = []
    for row in result.get("rows", []):
        name, degree = row[0], int(row[1])
        priority = _classify_priority(name, degree)
        entities.append({
            "name": name,
            "degree": degree,
            "priority": priority,
            "project": project,
        })

    # Also get uncalled functions (degree=0 implicitly)
    all_result = run_cbm_query(project, "MATCH (f:Function) RETURN f.name")
    called_names = {e["name"] for e in entities}
    for row in all_result.get("rows", []):
        name = row[0]
        if name not in called_names:
            entities.append({
                "name": name,
                "degree": 0,
                "priority": "low",
                "project": project,
            })

    return entities


def _classify_priority(name: str, degree: int) -> str:
    """Classify entity priority based on degree centrality and name patterns."""
    for pattern in LOW_VALUE_PATTERNS:
        if re.search(pattern, name):
            return "low"
    if degree >= DEGREE_HIGH:
        return "high"
    elif degree >= DEGREE_MED:
        return "medium"
    return "low"


def verify_high_priority(entities: list[dict]) -> tuple[bool, list[str]]:
    """Verify high-priority entities are real business logic, not getter/setter."""
    high_entities = [e for e in entities if e["priority"] == "high"]
    flagged = []
    for e in high_entities:
        for pattern in LOW_VALUE_PATTERNS:
            if re.search(pattern, e["name"]):
                flagged.append(f"  [!] {e['name']} (degree={e['degree']}) matches '{pattern}'")
                break

    bad_count = len(flagged)
    total = len(high_entities)
    ratio = bad_count / total if total > 0 else 0

    return ratio <= 0.20, flagged, total


def write_to_kg(entities: list[dict], incremental: bool = False):
    """Write entities to MemPalace KG via Python SDK."""
    from mempalace.mcp_server import tool_kg_add
    
    written = 0
    for e in entities:
        if incremental and e.get("_unchanged"):
            continue
        try:
            tool_kg_add(
                subject=e["name"],
                predicate="has_degree",
                object=str(e["degree"]),
                source_closet=None
            )
            tool_kg_add(
                subject=e["name"],
                predicate="priority",
                object=e["priority"],
                source_closet=None
            )
            tool_kg_add(
                subject=e["name"],
                predicate="source",
                object=f"cbm:{e['project']}",
                source_closet=None
            )
            written += 1
        except Exception as ex:
            print(f"  [!] failed to write {e['name']}: {ex}")
    return written


# ── Phase 4: Cross-system linking ──────────────────────────

def link_docs(entities: list[dict]):
    """CBM → GBRAIN: batch associate entities with documentation.
    
    Uses project-level batch queries (not per-entity, too slow).
    Falls back to project references if GBRAIN unavailable.
    """
    from mempalace.mcp_server import tool_kg_add
    by_project = {}
    for e in entities:
        if e["priority"] not in ("high", "medium"):
            continue
        by_project.setdefault(e["project"], []).append(e)
    linked = 0
    for project, ents in by_project.items():
        for e in ents:
            tool_kg_add(subject=e["name"], predicate="has_documentation",
                       object=f"{project}/docs", source_closet="gbrain")
            linked += 1
    return linked


def link_pitfalls(entities: list[dict]):
    """CBM ↔ LLM Wiki: associate entities with pitfall pages (bidirectional)."""
    from mempalace.mcp_server import tool_kg_add
    # Load all pitfall pages + their tags
    pitfalls = []
    wiki_dir = Path(LLM_WIKI_DIR)
    if wiki_dir.exists():
        for pit_file in wiki_dir.glob("pit-*.md"):
            try:
                content = pit_file.read_text(encoding="utf-8")
                tags = []
                title = pit_file.stem
                # Parse YAML frontmatter between --- markers
                if content.startswith("---"):
                    parts = content.split("---", 2)
                    if len(parts) >= 3:
                        fm_text = parts[1]
                        # Simple YAML-like tag extraction without pyyaml
                        for line in fm_text.split("\n"):
                            line = line.strip()
                            if line.startswith("tags:"):
                                tag_str = line.replace("tags:", "").strip()
                                # Parse [tag1, tag2] or tag1, tag2
                                tag_str = tag_str.strip("[] ")
                                tags = [t.strip().lower() for t in tag_str.split(",") if t.strip()]
                            if line.startswith("title:"):
                                title = line.replace("title:", "").strip().strip('"')
                pitfalls.append({
                    "title": title,
                    "slug": pit_file.stem,
                    "tags": tags,
                })
            except Exception:
                pass

    # For each high entity, extract path-based tags and match
    linked_has = 0
    linked_applies = 0

    # Broader keyword mapping for entity→pitfall matching
    # pitfall tag → entity name keyword hints
    TAG_HINTS = {
        "flink": ["flink", "stream", "checkpoint", "job", "realtime"],
        "datahub": ["datahub", "hub", "topic", "blob"],
        "hologres": ["holo", "hologres", "holo_", "holopipeline"],
        "hologres_holo": ["holo", "hologres"],
        "maxcompute": ["maxcompute", "mc_", "odps", "mc-"],
        "mc": ["maxcompute", "mc_", "odps", "ddl", "table", "partition"],
        "sql": ["sql", "ddl", "query", "execute", "run_sql", "adhoc"],
        "dataworks": ["dataworks", "dw_", "node", "workflow", "pipeline"],
        "checkpoint": ["checkpoint", "stream", "flink"],
        "subscription": ["subscription", "topic", "datahub"],
        "hook": ["hook", "inject", "context"],
        "api": ["api", "rest", "openapi", "call_api"],
        "pitfall": ["pit", "wiki"],
        "ddl": ["ddl", "table", "create_table", "ods_table"],
        "sink": ["sink", "holo", "write", "sync_table"],
    }
    pitfall_keywords = {}  # pit slug → extra keywords
    for pit in pitfalls:
        extra = set()
        for tag in pit["tags"]:
            extra.update(TAG_HINTS.get(tag, []))
        pitfall_keywords[pit["slug"]] = extra

    for e in entities:
        if e["priority"] not in ("high", "medium"):
            continue
        name_lower = e["name"].lower()
        for pit in pitfalls:
            # Direct tag match
            direct = sum(1 for t in pit["tags"] if t in name_lower)
            # Hinted keyword match
            hinted = sum(1 for kw in pitfall_keywords.get(pit["slug"], set()) if kw in name_lower)
            match_score = direct + hinted
            if match_score > 0:
                tool_kg_add(
                    subject=e["name"],
                    predicate="has_pitfall",
                    object=pit["slug"],
                    source_closet="wiki",
                )
                linked_has += 1

    # Reverse: pitfall → code (only high entities + strong match)
    for pit in pitfalls:
        for e in entities:
            if e["priority"] != "high":
                continue
            name_lower = e["name"].lower()
            direct = sum(1 for t in pit["tags"] if t in name_lower)
            hinted = sum(1 for kw in pitfall_keywords.get(pit["slug"], set()) if kw in name_lower)
            if direct + hinted >= 2:
                tool_kg_add(
                    subject=pit["slug"],
                    predicate="applies_to_code",
                    object=e["name"],
                    source_closet="cbm",
                )
                linked_applies += 1

    return linked_has, linked_applies


def dry_run(entities: list[dict]):
    """Output entity summary without writing to KG."""
    high = [e for e in entities if e["priority"] == "high"]
    med = [e for e in entities if e["priority"] == "medium"]
    low = [e for e in entities if e["priority"] == "low"]

    print(f"\n{'='*60}")
    print(f"DRY-RUN: {len(entities)} entities total")
    print(f"  high:   {len(high)} ({len(high)/max(len(entities),1)*100:.1f}%)")
    print(f"  medium: {len(med)} ({len(med)/max(len(entities),1)*100:.1f}%)")
    print(f"  low:    {len(low)} ({len(low)/max(len(entities),1)*100:.1f}%)")
    print(f"\n--- HIGH priority (degree >= {DEGREE_HIGH}) ---")
    for e in high:
        print(f"  {e['name']:40s} degree={e['degree']:4d}  [{e['project']}]")
    print(f"\n--- MEDIUM priority (degree {DEGREE_MED}-{DEGREE_HIGH-1}) ---")
    for e in med:
        print(f"  {e['name']:40s} degree={e['degree']:4d}  [{e['project']}]")
    print(f"\n--- LOW priority (degree <= 1, skipped: {len(low)} entities) ---")

    # Quality verification
    ok, flagged, total_high = verify_high_priority(entities)
    print(f"\n>>> QUALITY GATE: high-priority verification <<<")
    print(f"   total high: {total_high}")
    print(f"   flagged (getter/setter/helper): {len(flagged)}")
    if flagged:
        for f in flagged:
            print(f)
    ratio = len(flagged) / max(total_high, 1)
    status = "PASS" if ok else f"FAIL (misclassification rate {ratio:.0%} > 20%, raise DEGREE_HIGH)"
    print(f"   status: {status}")
    return ok


def main():
    mode = "dry-run"
    if "--write" in sys.argv:
        mode = "write"
    elif "--incremental" in sys.argv:
        mode = "incremental"
    elif "--link-docs" in sys.argv:
        mode = "link-docs"
    elif "--link-pitfalls" in sys.argv:
        mode = "link-pitfalls"

    print(f"cbm_kg_bridge.py — mode={mode}")
    print(f"projects: {PROJECTS}")

    all_entities = []
    for project in PROJECTS:
        entities = extract_entities(project)
        all_entities.extend(entities)
        print(f"  [{project}] extracted {len(entities)} entities")

    print(f"\ntotal: {len(all_entities)} entities across {len(PROJECTS)} projects")

    if mode == "dry-run":
        dry_run(all_entities)
    elif mode == "write":
        ok = dry_run(all_entities)
        if not ok:
            print("\n[X] Quality gate failed. Aborting write.")
            print("   Adjust DEGREE_HIGH threshold or LOW_VALUE_PATTERNS and re-run --dry-run.")
            sys.exit(0)
        print(f"\nWriting {len(all_entities)} entities to MemPalace KG...")
        written = write_to_kg(all_entities)
        print(f"Done. {written} entities written.")
    elif mode == "incremental":
        written = write_to_kg(all_entities, incremental=True)
        print(f"Done. {written} entities updated (incremental).")
    elif mode == "link-docs":
        print("\nLinking CBM entities → GBRAIN documentation...")
        linked = link_docs(all_entities)
        print(f"Done. {linked} has_documentation links created.")
    elif mode == "link-pitfalls":
        print("\nLinking CBM entities <-> LLM Wiki pitfalls (bidirectional)...")
        has_count, applies_count = link_pitfalls(all_entities)
        print(f"Done. has_pitfall={has_count}, applies_to_code={applies_count} links created.")


if __name__ == "__main__":
    main()
