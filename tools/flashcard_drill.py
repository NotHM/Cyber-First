#!/usr/bin/env python3
"""Leitner spaced-repetition CLI flashcard trainer across all 96 Cyber-First decks."""
from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_all_decks() -> tuple[list[tuple[str, list[dict]]], int]:
    decks = []
    total = 0
    unit_dirs = sorted(
        d for d in ROOT.iterdir()
        if d.is_dir() and len(d.name) > 3 and d.name[:2].isdigit() and d.name[2] == "-"
    )
    for u in unit_dirs:
        unit_csv = u / "flashcards" / "unit-flashcards.csv"
        if unit_csv.exists():
            with unit_csv.open(newline="", encoding="utf-8") as f:
                cards = list(csv.DictReader(f))
                decks.append((f"{u.name[:2]} (Master)", cards))
                total += len(cards)
        for lesson_csv in sorted(u.glob("0*/flashcards.csv")):
            with lesson_csv.open(newline="", encoding="utf-8") as f:
                cards = list(csv.DictReader(f))
                decks.append((f"{u.name[:2]}/{lesson_csv.parent.name[:2]}", cards))
                total += len(cards)
    return decks, total


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Flashcard Spaced-Repetition Drill")
    parser.add_argument("--summary", action="store_true", help="Print deck & card statistics")
    parser.add_argument("--unit", help="Drill unit flashcards e.g. 01")
    parser.add_argument("--count", type=int, default=10, help="Number of cards to drill")
    args = parser.parse_args()

    decks, total = load_all_decks()
    if args.summary or not args.unit:
        print(f"=== Cyber-First Flashcards Summary ===")
        print(f"Total Decks: {len(decks)} (16 Unit + {len(decks) - 16} Lesson)")
        print(f"Total Card Entries: {total}")
        return

    u_prefix = args.unit.zfill(2)
    pool = []
    for label, cards in decks:
        if label.startswith(f"{u_prefix} (Master)"):
            pool.extend(cards)
    if not pool:
        print(f"No master deck found for Unit {u_prefix}")
        return

    sample = random.Random(42).sample(pool, min(args.count, len(pool)))
    print(f"=== Leitner Drill — Unit {u_prefix} ({len(sample)} cards) ===")
    for i, c in enumerate(sample, 1):
        print(f"\n[{i}/{len(sample)}] ({c['Bloom']} · {c['Standard']} · {c['Topic']})")
        print(f"  Q: {c['Front']}")
        try:
            ans = input("  Press Enter to reveal (or 'q' to quit): ").strip().lower()
        except EOFError:
            ans = ""
        print(f"  A: {c['Back']}")
        if ans == "q":
            break


if __name__ == "__main__":
    main()
