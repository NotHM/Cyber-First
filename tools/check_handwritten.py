#!/usr/bin/env python3
"""Verify paper-first handwritten_check.py submissions against instructor specs."""
from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load module: {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_unit(u_num: str) -> tuple[bool, list[str]]:
    spec_path = ROOT / "tools" / "handwritten_specs" / f"unit_{u_num}_spec.py"
    sub_path = ROOT / "0-student_files" / f"unit-{u_num}" / "handwritten_check.py"
    if not spec_path.exists() or not sub_path.exists():
        return False, [f"Missing spec or submission for Unit {u_num}"]
    spec_mod = load_module(spec_path, f"unit_{u_num}_spec")
    sub_mod = load_module(sub_path, f"unit_{u_num}_sub")
    errs = spec_mod.verify(sub_mod)
    return len(errs) == 0, errs


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Paper-First Handwritten Verifier")
    parser.add_argument("--unit", help="Check specific unit (e.g. 01)")
    parser.add_argument("--all", action="store_true", help="Check all 16 units")
    parser.add_argument("--strict", action="store_true", help="Exit 1 unless checked unit(s) pass")
    args = parser.parse_args()

    units = [args.unit.zfill(2)] if args.unit else [f"{i:02d}" for i in range(1, 17)]
    passed = 0
    for u in units:
        ok, errs = check_unit(u)
        if ok:
            passed += 1
            print(f"[Unit {u}] Handwritten paper-to-code verification PASSED")
        else:
            print(f"[Unit {u}] PENDING ({len(errs)} item(s)): {'; '.join(errs)}")
    print(f"Handwritten Summary: {passed}/{len(units)} complete")
    if args.strict and passed < len(units):
        sys.exit(1)


if __name__ == "__main__":
    main()
