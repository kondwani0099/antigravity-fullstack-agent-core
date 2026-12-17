#!/usr/bin/env python3
"""
Antigravity Full-Stack Agent Core (AFAC) — Dynamic Verification Runner
Detects backend, frontend, security, and project structural health and reports results.

Status semantics (never misreport what did not run):
  PASS  — the check actually executed and succeeded.
  FAIL  — the check executed and reported errors.
  SKIP  — the check did NOT run (not configured / tool missing / no tests found).
          SKIP is never shown as PASS, so "nothing was tested" cannot masquerade
          as a green verification.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# Fix stdout/stderr encoding issues on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]

# Individual check status values.
PASS = "PASS"
FAIL = "FAIL"
SKIP = "SKIP"

# Process exit codes.
EXIT_PASS = 0         # every check ran and passed
EXIT_FAIL = 1         # at least one check failed
EXIT_INCOMPLETE = 2   # some checks were skipped (did not run)

# Verdict label used when checks ran but some were skipped.
INCOMPLETE = "INCOMPLETE"


def run_command(cmd: list[str], cwd: Path = ROOT, env: dict | None = None) -> tuple[bool, str]:
    """Execute shell command cleanly and return (success, output)."""
    try:
        res = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
            shell=(sys.platform == "win32"),
            env=env,
        )
        output = (res.stdout + "\n" + res.stderr).strip()
        return res.returncode == 0, output
    except Exception as err:
        return False, str(err)


def verify_depth() -> int:
    """Recursion guard: how deeply verify.py is already running (via env)."""
    try:
        return int(os.environ.get("AFAC_VERIFY_DEPTH", "0"))
    except ValueError:
        return 0


def last_line(detail: str) -> str:
    """Return the last non-empty output line (e.g. pytest's count summary)."""
    lines = [ln.strip() for ln in (detail or "").splitlines() if ln.strip()]
    return lines[-1] if lines else ""


def summary_line(detail: str) -> str:
    """Return a results-summary line (e.g. '5 passed in 1.82s') if present."""
    line = last_line(detail)
    lowered = line.lower()
    if "passed" in lowered or "failed" in lowered or "no tests ran" in lowered:
        return line
    return ""


def preview(detail: str, max_chars: int = 240) -> str:
    """Return a compact single-line preview of multi-line command output."""
    lines = [ln.strip() for ln in (detail or "").splitlines() if ln.strip()]
    if not lines:
        return ""
    text = " | ".join(lines[:2])
    if len(lines) > 2:
        text += f" | … (+{len(lines) - 2} more)"
    return text[:max_chars]


def find_python_test_files() -> list[Path]:
    """Discover Python test files (test_*.py / *_test.py) across the workspace."""
    patterns = ("test_*.py", "*_test.py")
    found: set[Path] = set()
    for base in (ROOT / "tests", ROOT / "backend", ROOT / "frontend"):
        if base.is_dir():
            for pattern in patterns:
                found.update(base.rglob(pattern))
    for pattern in patterns:
        found.update(ROOT.glob(pattern))
    return sorted(found)


def pytest_cmd() -> list[str] | None:
    """Return a working pytest invocation, or None when pytest is unavailable."""
    if run_command([sys.executable, "-m", "pytest", "--version"])[0]:
        return [sys.executable, "-m", "pytest"]
    if shutil.which("pytest"):
        return ["pytest"]
    return None


def tool_cmd(name: str) -> list[str] | None:
    """Return [name] if the tool is on PATH, otherwise None."""
    return [name] if shutil.which(name) else None


def check_pytest() -> tuple[str, str]:
    """Run pytest if test files exist; otherwise SKIP (do not fake a pass)."""
    test_files = find_python_test_files()
    if not test_files:
        return SKIP, "No Python test files found (test_*.py / *_test.py). Nothing was tested."
    cmd = pytest_cmd()
    if cmd is None:
        return SKIP, f"pytest is not installed; {len(test_files)} test file(s) found but could not be run."
    if verify_depth() > 0:
        # Already inside a pytest run (e.g. AFAC's own tests calling main()/detect());
        # spawning pytest again would recurse forever.
        return SKIP, "Nested verify.py run detected — skipped subprocess pytest to avoid recursion."
    child_env = {**os.environ, "AFAC_VERIFY_DEPTH": str(verify_depth() + 1)}
    ok, out = run_command([*cmd, "-q"], env=child_env)
    if "no tests ran" in out.lower():
        return SKIP, "pytest ran but collected no tests. Nothing was actually tested."
    return (PASS if ok else FAIL), out


def check_backend() -> list[tuple[str, str, str]]:
    results = []

    # Python pytest
    status, detail = check_pytest()
    results.append(("pytest", status, detail))

    # Ruff
    cmd = tool_cmd("ruff")
    if cmd is None:
        results.append(("ruff", SKIP, "ruff is not installed. Check did not run."))
    else:
        ok, out = run_command([*cmd, "check", "."])
        results.append(("ruff", PASS if ok else FAIL, out))

    # Mypy
    cmd = tool_cmd("mypy")
    if cmd is None:
        results.append(("mypy", SKIP, "mypy is not installed. Check did not run."))
    else:
        ok, out = run_command([*cmd, "."])
        results.append(("mypy", PASS if ok else FAIL, out))

    return results


def check_go() -> list[tuple[str, str, str]]:
    results = []
    backend_dir = ROOT / "backend"
    go_mod = backend_dir / "go.mod" if (backend_dir / "go.mod").is_file() else ROOT / "go.mod"

    if not go_mod.is_file():
        results.append(("go.mod", SKIP, "No go.mod found. No Go checks ran."))
        return results

    cwd = go_mod.parent
    go_bin = tool_cmd("go")
    if go_bin is None:
        results.append(("go vet", SKIP, "go is not installed. Check did not run."))
        results.append(("go test", SKIP, "go is not installed. Check did not run."))
    else:
        ok, out = run_command([*go_bin, "vet", "./..."], cwd=cwd)
        results.append(("go vet", PASS if ok else FAIL, out))

        ok, out = run_command([*go_bin, "test", "./..."], cwd=cwd)
        if ok and "[no test files]" in out and "\nok " not in f"\n{out}":
            results.append(("go test", SKIP, "go test ran but found no Go test files. Nothing was tested."))
        else:
            results.append(("go test", PASS if ok else FAIL, out))

    lint_bin = tool_cmd("golangci-lint")
    if lint_bin is None:
        results.append(("golangci-lint", SKIP, "golangci-lint is not installed. Check did not run."))
    else:
        ok, out = run_command([*lint_bin, "run"], cwd=cwd)
        results.append(("golangci-lint", PASS if ok else FAIL, out))

    return results


def check_frontend() -> list[tuple[str, str, str]]:
    results = []
    frontend_dir = ROOT / "frontend"
    pkg_file = frontend_dir / "package.json" if (frontend_dir / "package.json").is_file() else ROOT / "package.json"

    if not pkg_file.is_file():
        results.append(("package.json", SKIP, "No frontend package.json found. No frontend checks ran."))
        return results

    try:
        scripts = json.loads(pkg_file.read_text(encoding="utf-8")).get("scripts", {})
    except (OSError, json.JSONDecodeError) as exc:
        results.append(("package.json", FAIL, f"Could not parse {pkg_file.name}: {exc}"))
        return results

    cwd = pkg_file.parent
    for script in ("lint", "type-check", "test", "build"):
        if script not in scripts:
            results.append((script, SKIP, f"npm script '{script}' is not defined in package.json. Check did not run."))
            continue
        ok, out = run_command(["npm", "run", script], cwd=cwd)
        results.append((script, PASS if ok else FAIL, out))

    return results


def check_security() -> tuple[str, str]:
    sec_script = ROOT / "scripts" / "security_check.py"
    if not sec_script.is_file():
        return SKIP, "Security script not found. Check did not run."
    ok, out = run_command([sys.executable, str(sec_script)])
    return (PASS if ok else FAIL), out


def detect() -> list[dict]:
    """Run every check and return structured results (section, name, status, detail)."""
    checks: list[dict] = []
    for name, status, detail in check_backend():
        checks.append({"section": "BACKEND", "name": name, "status": status, "detail": detail})
    for name, status, detail in check_go():
        checks.append({"section": "GO", "name": name, "status": status, "detail": detail})
    for name, status, detail in check_frontend():
        checks.append({"section": "FRONTEND", "name": name, "status": status, "detail": detail})
    status, detail = check_security()
    checks.append({"section": "SECURITY", "name": "secrets & static analysis", "status": status, "detail": detail})
    return checks


def summarize(checks: list[dict]) -> tuple[str, int]:
    """Derive the overall verdict and process exit code from check results."""
    statuses = [c["status"] for c in checks]
    if FAIL in statuses:
        return FAIL, EXIT_FAIL
    if SKIP in statuses:
        return INCOMPLETE, EXIT_INCOMPLETE
    return PASS, EXIT_PASS


def main() -> int:
    checks = detect()
    verdict, code = summarize(checks)

    print("========================================")
    print("AFAC VERIFICATION")
    print("========================================")

    skipped = 0
    failed = 0
    current_section = None
    for check in checks:
        if check["section"] != current_section:
            current_section = check["section"]
            print(f"\n[{current_section}]")

        name, status, detail = check["name"], check["status"], check["detail"]
        if status == PASS:
            print(f"  [PASS] {name}")
            summary = summary_line(detail)
            if summary:
                print(f"         {summary}")
        elif status == SKIP:
            skipped += 1
            print(f"  [SKIP] {name}")
            print(f"         ⚠ NOT RUN — {preview(detail)}")
        else:
            failed += 1
            print(f"  [FAIL] {name}")
            print(f"         Error: {preview(detail)}")

    print("\n========================================")
    print(f"RESULT: {verdict}")
    if failed:
        print(f"  {failed} check(s) FAILED.")
    if skipped:
        print(f"  WARNING: {skipped} check(s) were SKIPPED and did NOT actually run.")
        print("  This is NOT full verification — do not report it as verified.")
    print("========================================")

    return code


if __name__ == "__main__":
    sys.exit(main())
