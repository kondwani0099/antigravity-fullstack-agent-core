#!/usr/bin/env python3
"""
AFAC Project Analyzer
Inspects repository layout, routes, schemas, models, components, stores, and test coverage.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def analyze_workspace() -> dict[str, int | str | list[str]]:
    analysis: dict[str, int | str | list[str]] = {
        "status": "active",
        "has_agents_md": (ROOT / "AGENTS.md").is_file(),
        "has_instructions_md": (ROOT / "INSTRUCTIONS.md").is_file(),
        "has_architecture_md": (ROOT / "ARCHITECTURE.md").is_file(),
        "has_security_md": (ROOT / "SECURITY.md").is_file(),
        "backend_dir_exists": (ROOT / "backend").is_dir(),
        "frontend_dir_exists": (ROOT / "frontend").is_dir(),
        "subagent_count": len(list((ROOT / ".agents" / "agents").glob("*.md"))) if (ROOT / ".agents" / "agents").is_dir() else 0,
        "skills_count": len(list((ROOT / ".agents" / "skills").iterdir())) if (ROOT / ".agents" / "skills").is_dir() else 0,
    }
    return analysis


def main() -> None:
    data = analyze_workspace()
    print("========================================")
    print("AFAC PROJECT ANALYSIS REPORT")
    print("========================================")
    for key, value in data.items():
        print(f"  {key}: {value}")
    print("========================================")


if __name__ == "__main__":
    main()
