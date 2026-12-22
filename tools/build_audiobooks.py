#!/usr/bin/env python3
"""Validate (and optionally synthesize offline) Cyber-First spoken-word audiobook episodes."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def validate_script(path: Path) -> list[str]:
    errs = []
    if not path.exists():
        return [f"Missing script: {path}"]
    txt = path.read_text(encoding="utf-8")
    if "```" in txt:
        errs.append(f"{path.name}: contains raw fenced code blocks (not spoken-word clean)")
    if "$$" in txt or "\\frac" in txt:
        errs.append(f"{path.name}: contains raw LaTeX syntax")
    if "[PAUSE" not in txt:
        errs.append(f"{path.name}: missing [PAUSE ...] pacing cues")
    words = len(re.findall(r"\b\w+\b", txt))
    if words < 150:
        errs.append(f"{path.name}: only {words} words (< 150 minimum)")
    return errs


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Audiobook Script Validator & Compiler")
    parser.add_argument("--dry-run", action="store_true", help="Validate all 16 episode scripts without TTS audio synthesis")
    args = parser.parse_args()

    cfg = json.loads((ROOT / "audiobooks" / "audiobooks.config.json").read_text(encoding="utf-8"))
    all_errs = []
    count = 0
    total_words = 0
    for vol in cfg["volumes"]:
        for ep in vol["units"]:
            count += 1
            p = ROOT / ep["script"]
            errs = validate_script(p)
            all_errs.extend(errs)
            if p.exists():
                total_words += len(re.findall(r"\b\w+\b", p.read_text(encoding="utf-8")))
    print(f"[build_audiobooks] Checked {count} episode scripts ({total_words} total spoken words) -> {len(all_errs)} failure(s)")
    if all_errs:
        for e in all_errs:
            print("  ERR:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
