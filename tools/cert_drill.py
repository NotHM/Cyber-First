#!/usr/bin/env python3
"""
Cyber-First Self-Paced 8-Certification Practice Drill Engine

Reads aligned questions directly from all 16 Units' Mastery Exams and Quizzes
across 8 official credential tracks:
  itf-plus, a-plus, shell-bash, rhcsa, ccna, sec-plus, ehe, roadmap-cyber, all
"""
from __future__ import annotations

import argparse
import csv
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TRACKS = {
    "itf-plus": ("CompTIA-ITF+", "CompTIA ITF+ / Tech+ (FC0-U61/U71)"),
    "a-plus": ("CompTIA-A+", "CompTIA A+ (220-1101/1102 / 1201/1202)"),
    "shell-bash": ("Shell-Bash", "roadmap.sh Shell / Bash"),
    "rhcsa": ("RHCSA", "Red Hat RHCSA (EX200 RH124/RH134)"),
    "ccna": ("CCNA", "Cisco CCNA (200-301 ITN/SRWE/ENSA)"),
    "sec-plus": ("CompTIA-Sec+", "CompTIA Security+ (SY0-601/SY0-701)"),
    "ehe": ("EC-Council-EHE", "EC-Council Ethical Hacking Essentials (112-52)"),
    "roadmap-cyber": ("Roadmap-Cyber", "roadmap.sh Cyber Security"),
}


def find_unit_dirs() -> list[Path]:
    return sorted(
        d for d in ROOT.iterdir()
        if d.is_dir() and len(d.name) > 3 and d.name[:2].isdigit() and d.name[2] == "-"
    )


def load_bank() -> list[dict]:
    items = []
    for u in find_unit_dirs():
        key_file = u / "quizzes" / "unit-test-50-answer-key.md"
        kahoot_file = u / "quizzes" / "unit-test-50-kahoot.csv"
        if not key_file.exists() or not kahoot_file.exists():
            continue
        meta = {}
        for line in key_file.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*\*\*Q(\d+)\*\*\s*\|\s*\*\*([A-D])\*\*\s*\|\s*([^|]+)\|\s*`?([^`|]+)`?\s*\|\s*([^|]+)\|\s*(.+?)\s*\|$", line)
            if m:
                qno, corr, bloom, cert_raw, std, rationale = m.groups()
                cert_tok = cert_raw.replace("Cert:", "").strip()
                meta[int(qno)] = {
                    "corr": corr.strip(),
                    "bloom": bloom.strip(),
                    "cert": cert_tok,
                    "std": std.strip(),
                    "rationale": rationale.strip(),
                }
        with kahoot_file.open(newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))[1:]
        for idx, row in enumerate(rows, start=1):
            if len(row) == 7 and idx in meta:
                items.append({
                    "unit": u.name[:2],
                    "q": row[0],
                    "choices": row[1:5],
                    "correct_idx": int(row[6]) - 1,
                    **meta[idx],
                })
    return items


def main():
    parser = argparse.ArgumentParser(description="Cyber-First 8-Certification Practice Drill Engine")
    parser.add_argument("--list", action="store_true", help="List certification tracks and question counts")
    parser.add_argument("--exam", default="all", help="Certification track slug (or 'all')")
    parser.add_argument("--unit", help="Filter specific unit e.g. 13")
    parser.add_argument("--mode", choices=("study", "exam"), default="study", help="study reveals explanations immediately; exam scores at end")
    parser.add_argument("--count", type=int, default=15, help="Questions per drill session")
    args = parser.parse_args()

    bank = load_bank()
    if args.list:
        print("=== Cyber-First 8-Certification Question Bank ===")
        print(f"Total loaded exam items across 16 units: {len(bank)}")
        for slug, (tok, desc) in TRACKS.items():
            cnt = sum(1 for it in bank if it["cert"] == tok)
            print(f"  {slug:<15} [{tok:<15}] -> {cnt:>3} items  | {desc}")
        return

    pool = bank
    if args.unit:
        u = args.unit.zfill(2)
        pool = [it for it in pool if it["unit"] == u]
    if args.exam != "all":
        if args.exam not in TRACKS:
            print(f"Unknown --exam '{args.exam}'. Valid: {', '.join(TRACKS)}, all", file=sys.stderr)
            sys.exit(2)
        tok = TRACKS[args.exam][0]
        pool = [it for it in pool if it["cert"] == tok]

    if not pool:
        print("No matching items found for those filters.")
        return

    chosen = random.Random(2026).sample(pool, min(args.count, len(pool)))
    print(f"=== Cert Drill ({args.exam} · mode={args.mode} · {len(chosen)} questions) ===")
    score = 0
    letters = "ABCD"
    answered = 0
    for idx, it in enumerate(chosen, 1):
        print(f"\nQ{idx} [Unit {it['unit']} · {it['bloom']} · {it['cert']}]: {it['q']}")
        for lbl, opt in zip(letters, it["choices"]):
            print(f"  {lbl}. {opt}")
        try:
            raw = input("Your answer (A/B/C/D or q): ").strip().upper()
        except EOFError:
            print("(non-interactive EOF preview; skipping remaining prompts)")
            break
        if raw == "Q":
            break
        answered += 1
        correct_l = letters[it["correct_idx"]]
        ok = raw == correct_l
        if ok:
            score += 1
        if args.mode == "study":
            status = "CORRECT" if ok else f"INCORRECT (Correct: {correct_l})"
            print(f"  -> {status}: {it['rationale']}")

    if answered:
        print(f"\nScore: {score}/{answered} ({100.0 * score / answered:.1f}%)")


if __name__ == "__main__":
    main()
