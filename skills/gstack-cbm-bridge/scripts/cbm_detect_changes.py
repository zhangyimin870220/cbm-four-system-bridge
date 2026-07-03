#!/usr/bin/env python3
"""cbm_detect_changes.py — PreToolUse Hook (Phase 5.1)

Watches Write/Edit/multi_edit tool calls. Runs CBM detect_changes
on the current repo and outputs affected symbols + risk levels as advisory.
Non-blocking: timeout 5s → exit 0.

Path: D:\new_soft_ware\.codebuddy\hooks\cbm_detect_changes.py
"""

import json
import os
import subprocess
import sys

CBM_EXE = os.path.expandvars(
    r"C:\Users\ak000\AppData\Local\Programs\codebase-memory-mcp\codebase-memory-mcp.exe"
)
TIMEOUT_S = 5
WATCH_TOOLS = {"Write", "Edit", "multi_edit"}


def main():
    payload = {}
    try:
        raw = sys.stdin.buffer.read()
        if raw:
            payload = json.loads(raw.decode("utf-8", errors="replace"))
    except Exception:
        pass

    tool_name = payload.get("tool_name", "")
    if tool_name not in WATCH_TOOLS:
        sys.exit(0)

    cwd = payload.get("cwd", os.getcwd())
    if not os.path.isdir(os.path.join(cwd, ".git")):
        sys.exit(0)

    try:
        result = subprocess.run(
            [CBM_EXE, "cli", "detect_changes",
             json.dumps({"repo_path": cwd})],
            capture_output=True, text=True, timeout=TIMEOUT_S
        )
        for line in (result.stdout + result.stderr).split("\n"):
            line = line.strip()
            if line.startswith("{"):
                try:
                    data = json.loads(line)
                    symbols = data.get("affected_symbols", [])
                    if symbols:
                        for s in symbols[:5]:
                            name = s.get("name", "?")
                            risk = s.get("risk", "?")
                            print(f"[CBM] affected: {name} (risk={risk})", file=sys.stderr)
                    break
                except json.JSONDecodeError:
                    continue
    except subprocess.TimeoutExpired:
        pass
    except Exception:
        pass

    sys.exit(0)


if __name__ == "__main__":
    main()
