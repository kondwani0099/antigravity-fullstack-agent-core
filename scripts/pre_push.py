#!/usr/bin/env python3
"""
AFAC Pre-Push & Pre-CI/CD Gate Runner
Executes structural validation, security checks, and test/verification scripts
before code is pushed to a remote repository.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]


def run_step(label: str, script_path: Path) -> tuple[str, int, str]:
    """Run a Python gate script and return (label, exit_code, combined_output)."""
    if not script_path.is_file():
        return label, -1, f"Script not found: {script_path.relative_to(ROOT)}"
    res = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    output = (res.stdout + "\n" + res.stderr).strip()
    return label, res.returncode, output


def run_gate(strict: bool = False) -> int:
    """Execute validation, security check, and verification suite in order."""
    print("========================================")
    print("AFAC PRE-PUSH / PRE-CI/CD GATE")
    print("========================================")

    steps = [
        ("Structural Validation", ROOT / "scripts" / "validate.py"),
        ("Security & Secret Scan", ROOT / "scripts" / "security_check.py"),
        ("Test & Verification Suite", ROOT / "scripts" / "verify.py"),
    ]

    blocked = False
    incomplete = False

    for label, script_path in steps:
        _, code, output = run_step(label, script_path)
        if code == 0:
            print(f"[PASS] {label}")
        elif code == 2 and script_path.name == "verify.py":
            incomplete = True
            status_tag = "FAIL" if strict else "WARN"
            print(f"[{status_tag}] {label} (exit 2: some optional checks were SKIPPED)")
            if strict:
                blocked = True
        elif code == -1:
            print(f"[SKIP] {label} ({output})")
            if strict:
                blocked = True
        else:
            blocked = True
            print(f"[FAIL] {label} (exit {code})")
            if output:
                for line in output.splitlines()[:15]:
                    print(f"       {line}")

    print("========================================")
    if blocked:
        print("PRE-PUSH GATE: BLOCKED — fix failing security/testing checks before pushing.")
        print("========================================")
        return 1
    if incomplete:
        print("PRE-PUSH GATE: PASSED WITH WARNINGS — all executed checks passed; some stack checks were skipped.")
        print("========================================")
        return 0
    print("PRE-PUSH GATE: PASSED — safe to push.")
    print("========================================")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run AFAC pre-push security and testing gate.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Block push if any check is skipped/incomplete (e.g. verify.py exits 2).",
    )
    args = parser.parse_args(argv)
    return run_gate(strict=args.strict)


if __name__ == "__main__":
    sys.exit(main())
