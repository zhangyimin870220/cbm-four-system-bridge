#!/usr/bin/env python3
"""cbm_entity_sync.py — PostToolUse Hook (Phase 5.2)

Watches Git commit operations. After commit: incremental CBM re-index
+ cbm_kg_bridge.py --incremental to update entity valid_from timestamps.
Non-blocking: timeout 30s → exit 0.

Path: D:\new_soft_ware\.codebuddy\hooks\cbm_entity_sync.py
"""

import json
import os
import re
import subprocess
import sys

CBM_EXE = os.path.expandvars(
    r"C:\Users\ak000\AppData\Local\Programs\codebase-memory-mcp\codebase-memory-mcp.exe"
)
BRIDGE_SCRIPT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "scripts", "hooks", "cbm_kg_bridge.py"
)
PYTHON_EXE = os.path.expandvars(
    r"C:\Users\ak000\.workbuddy\binaries\python\versions\3.13.12\python.exe"
)
TIMEOUT_S = 30


def main():
    payload = {}
    try:
        raw = sys.stdin.buffer.read()
        if raw:
            payload = json.loads(raw.decode("utf-8", errors="replace"))
    except Exception:
        pass

    tool_name = payload.get("tool_name", "")
    if tool_name != "bash":
        sys.exit(0)

    tool_input = payload.get("tool_input", {})
    cmd = tool_input.get("command", "") if isinstance(tool_input, dict) else str(tool_input)

    if not re.search(r"git\s+commit", cmd, re.IGNORECASE):
        sys.exit(0)

    cwd = payload.get("cwd", os.getcwd())

    try:
        print("[CBM] re-indexing after commit...", file=sys.stderr)
        subprocess.run(
            [CBM_EXE, "cli", "index_repository",
             json.dumps({"repo_path": cwd})],
            capture_output=True, timeout=TIMEOUT_S
        )
    except Exception:
        pass

    try:
        print("[CBM] syncing entities to KG...", file=sys.stderr)
        subprocess.run(
            [PYTHON_EXE, BRIDGE_SCRIPT, "--incremental"],
            capture_output=True, timeout=TIMEOUT_S
        )
    except Exception:
        pass

    sys.exit(0)


if __name__ == "__main__":
    main()
