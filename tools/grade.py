#!/usr/bin/env python3
"""
Cyber-First Automated Red -> Green TDD & Bash Lab Gradebook (16 Units · 1,600 Points)

Evaluates student progress across all 16 units:
  - Python TDD Lab     (40 pts): 0-student_files/unit-XX/test_lab.py vs lab.py
  - Bash Security Lab  (30 pts): 0-student_files/unit-XX/test_bash_lab.sh vs lab.sh
  - Capstone Project   (30 pts): 0-student_files/projects/unit-XX/test_project.py vs project_starter.py

Teacher reference verification mode (`--reference`) swaps implementations cleanly
against `XX-Unit-Name/code/{unit_solutions.py, unit_solutions.sh, project_solution.py}`
to confirm 1,600 / 1,600 reference pass without modifying student starter files.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_unit_dirs() -> list[Path]:
    return sorted(
        d for d in ROOT.iterdir()
        if d.is_dir() and len(d.name) > 3 and d.name[:2].isdigit() and d.name[2] == "-"
    )


def run_py_suite(test_file: Path, impl_file: Path, module_name: str) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        shutil.copy2(test_file, td / test_file.name)
        shutil.copy2(impl_file, td / f"{module_name}.py")
        res = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", test_file.name],
            cwd=td,
            capture_output=True,
            text=True,
        )
        out = (res.stdout + res.stderr).strip()
        return res.returncode == 0, out


def run_bash_suite(test_sh: Path, impl_sh: Path) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        shutil.copy2(test_sh, td / test_sh.name)
        target_impl = td / "impl.sh"
        shutil.copy2(impl_sh, target_impl)
        res = subprocess.run(
            ["bash", str(td / test_sh.name)],
            cwd=td,
            env={"PATH": "/usr/local/bin:/usr/bin:/bin:/opt/homebrew/bin", "CYBER_LAB_IMPL": str(target_impl)},
            capture_output=True,
            text=True,
        )
        out = (res.stdout + res.stderr).strip()
        return res.returncode == 0, out


def grade_unit(u_dir: Path, reference: bool = False) -> dict[str, object]:
    u_num = u_dir.name[:2]
    s_dir = ROOT / "0-student_files" / f"unit-{u_num}"
    p_dir = ROOT / "0-student_files" / "projects" / f"unit-{u_num}"

    py_impl = (u_dir / "code" / "unit_solutions.py") if reference else (s_dir / "lab.py")
    sh_impl = (u_dir / "code" / "unit_solutions.sh") if reference else (s_dir / "lab.sh")
    proj_impl = (u_dir / "code" / "project_solution.py") if reference else (p_dir / "project_starter.py")

    py_ok, py_msg = run_py_suite(s_dir / "test_lab.py", py_impl, "lab")
    sh_ok, sh_msg = run_bash_suite(s_dir / "test_bash_lab.sh", sh_impl)
    pr_ok, pr_msg = run_py_suite(p_dir / "test_project.py", proj_impl, "project_starter")

    score = (40 if py_ok else 0) + (30 if sh_ok else 0) + (30 if pr_ok else 0)
    return {
        "unit": u_num,
        "slug": u_dir.name,
        "py_ok": py_ok,
        "sh_ok": sh_ok,
        "pr_ok": pr_ok,
        "score": score,
        "max_score": 100,
        "msgs": {"py": py_msg, "sh": sh_msg, "pr": pr_msg},
    }


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Automated Red -> Green Lab Gradebook")
    parser.add_argument("--unit", help="Evaluate single unit e.g. 01")
    parser.add_argument("--reference", action="store_true", help="Grade teacher reference solutions instead of student starters")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero unless 100%% of evaluated units score 100/100")
    args = parser.parse_args()

    units = find_unit_dirs()
    if args.unit:
        u_target = args.unit.zfill(2)
        units = [u for u in units if u.name.startswith(f"{u_target}-")]
        if not units:
            print(f"ERROR: Unit '{args.unit}' not found", file=sys.stderr)
            sys.exit(2)

    mode = "TEACHER REFERENCE" if args.reference else "STUDENT WORKSPACE"
    print(f"=== Cyber-First Automated Gradebook ({mode}) ===")
    print(f"{'Unit':<6} {'Python(40)':<12} {'Bash(30)':<10} {'Project(30)':<12} {'Score':<10}")
    print("-" * 56)
    total = 0
    possible = 0
    for u in units:
        res = grade_unit(u, reference=args.reference)
        total += res["score"]
        possible += res["max_score"]
        py_s = "GREEN (40)" if res["py_ok"] else "RED (0)"
        sh_s = "GREEN (30)" if res["sh_ok"] else "RED (0)"
        pr_s = "GREEN (30)" if res["pr_ok"] else "RED (0)"
        print(f"{res['unit']:<6} {py_s:<12} {sh_s:<10} {pr_s:<12} {res['score']}/100")
        if args.reference and res["score"] != 100:
            for k, msg in res["msgs"].items():
                print(f"  [{k}] {msg}")
    print("-" * 56)
    pct = (100.0 * total / possible) if possible else 0.0
    print(f"Total Score: {total} / {possible} ({pct:.1f}%)")
    if args.strict and total < possible:
        sys.exit(1)


if __name__ == "__main__":
    main()
