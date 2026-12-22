#!/usr/bin/env python3
"""Validate interactive pause-and-think student active-recall audio coach scripts across Units 01-16."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Student Guided Audio Coach Validator")
    parser.add_argument("--dry-run", action="store_true", help="Validate all 16 interactive guided-audio-coach scripts")
    args = parser.parse_args()

    unit_dirs = sorted(
        d for d in ROOT.iterdir()
        if d.is_dir() and len(d.name) > 3 and d.name[:2].isdigit() and d.name[2] == "-"
    )
    errs = []
    prompts = 0
    for u in unit_dirs:
        p = u / "audiobook" / "guided-audio-coach-script.md"
        if not p.exists():
            errs.append(f"{u.name}: missing guided-audio-coach-script.md")
            continue
        txt = p.read_text(encoding="utf-8")
        if "```" in txt:
            errs.append(f"{u.name}: coach script contains raw fenced code block")
        cnt = len(re.findall(r"\[PAUSE\s+4s\]", txt))
        if cnt < 6:
            errs.append(f"{u.name}: coach script has {cnt} [PAUSE 4s] recall cues (< 6)")
        prompts += cnt
    print(f"[build_student_audio] Checked {len(unit_dirs)} coach scripts ({prompts} timed [PAUSE 4s] prompts) -> {len(errs)} failure(s)")
    if errs:
        for e in errs:
            print("  ERR:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
