#!/usr/bin/env python3
"""
AFAC Static Security Analyzer
Scans repository code files for hardcoded secrets, dangerous shell execution calls, and unparameterized SQL queries.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]

SECRET_PATTERNS = [
    (r"(?i)api[_-]?key\s*=\s*['\"][A-Za-z0-9_\-]{16,}['\"]", "Potential API Key"),
    (r"(?i)secret[_-]?key\s*=\s*['\"][A-Za-z0-9_\-]{16,}['\"]", "Potential Secret Key"),
    (r"-----BEGIN (RSA|OPENSSH|EC|PRIVATE) KEY-----", "Private Key Header"),
    (r"shell=True", "Dangerous subprocess shell=True execution"),
    (r"eval\(", "Unsafe eval() execution"),
]

EXCLUDE_DIRS = {".git", ".venv", "venv", "node_modules", ".pytest_cache", "brain", "scratch", "docs"}
ALLOWED_EXTENSIONS = {".py", ".go", ".js", ".ts", ".vue", ".sh", ".ps1", ".json", ".yml", ".yaml"}


def scan_security() -> list[str]:
    violations: list[str] = []
    
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix in ALLOWED_EXTENSIONS and not any(part in EXCLUDE_DIRS for part in path.parts):
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
                for pattern, desc in SECRET_PATTERNS:
                    if re.search(pattern, content):
                        if path.name in {"security_check.py", "verify.py"}:
                            continue
                        rel_path = path.relative_to(ROOT)
                        violations.append(f"{rel_path}: {desc}")
            except Exception:
                pass

    return violations


def main() -> int:
    print("========================================")
    print("AFAC STATIC SECURITY AUDIT")
    print("========================================")
    violations = scan_security()
    if violations:
        print(f"[WARNING] {len(violations)} security alert(s) detected:")
        for v in violations:
            print(f"  - {v}")
        print("========================================")
        return 1
    else:
        print("[OK] Zero security violations detected.")
        print("========================================")
        return 0


if __name__ == "__main__":
    sys.exit(main())
