#!/usr/bin/env python3
"""
Cyber-First — Objective 5-Pillar Course Coverage & Mastery Verification Engine

Independently audits EVERY standard and vocabulary term across the 3 archived blueprints:
  1. scope-and-sequence     (26-27ITSecuritySS.pdf: ITF+, A+, RHCSA, CCNA, Sec+, EHE, ADE)
  2. roadmap-shell-bash     (shell-bash.pdf complete skills matrix)
  3. roadmap-cyber-security (cyber-security.pdf complete skills matrix)

Five Objective Evidence Pillars:
  - TAUGHT    (unit/lesson readmes, slides, single-source book chapters)
  - TERMS     (master/lesson flashcards & glossaries)
  - PRACTICED (student worksheets, handwritten sheets, student labs/projects)
  - ASSESSED  (quizzes, 50-Q Mastery Exams, pre/post evaluations)
  - VERIFIED  (unittest suites, Bash test scripts, handwritten specs, rubrics)

Pure Python 3 stdlib (zero third-party deps).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLUEPRINTS_DIR = ROOT / "0-documentation" / "course-verification" / "blueprints"
REPORTS_DIR = ROOT / "0-documentation" / "course-verification" / "reports"
DASHBOARD_PATH = ROOT / "0-documentation" / "course-verification" / "README.md"

PILLARS = ("TAUGHT", "TERMS", "PRACTICED", "ASSESSED", "VERIFIED")


def classify_pillar(rel_path: str) -> str | None:
    p = rel_path.replace("\\", "/")
    if p.startswith("0-documentation/"):
        return None
    if "/test_" in p or p.startswith("tools/handwritten_specs/") or p.endswith("project-rubric.md"):
        return "VERIFIED"
    if "/quizzes/" in p or "/evaluations/" in p:
        return "ASSESSED"
    if "/flashcards" in p:
        return "TERMS"
    if p.startswith("0-student_files/") or "/handwritten/" in p or p.endswith("student-lesson.md") or "/projects/" in p:
        return "PRACTICED"
    if p.startswith("books/manuscripts/") or p.endswith("readme.md") or p.endswith("slides.md") or p.endswith("lesson-plan.md"):
        return "TAUGHT"
    return None


def index_corpus() -> dict[str, list[tuple[str, list[str]]]]:
    buckets: dict[str, list[tuple[str, list[str]]]] = {k: [] for k in PILLARS}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".csv", ".py", ".sh"):
            continue
        rel = str(path.relative_to(ROOT))
        if rel.startswith("dist/") or rel.startswith(".git/") or rel.startswith("tools/") and not rel.startswith("tools/handwritten_specs/"):
            continue
        pillar = classify_pillar(rel)
        if pillar is None:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        buckets[pillar].append((rel, lines))
    return buckets


def search_pillar(corpus_list: list[tuple[str, list[str]]], regex: re.Pattern) -> tuple[str, int, str] | None:
    for rel, lines in corpus_list:
        for i, ln in enumerate(lines, 1):
            if regex.search(ln):
                snippet = ln.strip()[:90]
                return rel, i, snippet
    return None


def audit_blueprint(bp_path: Path, corpus: dict[str, list[tuple[str, list[str]]]]) -> dict:
    bp = json.loads(bp_path.read_text(encoding="utf-8"))
    concept_results = []
    term_results = []

    for c in bp["concepts"]:
        rx = re.compile(c["pattern"], re.I)
        hits = {}
        missing = []
        for p in PILLARS:
            hit = search_pillar(corpus[p], rx)
            hits[p] = hit
            if hit is None:
                missing.append(p)
        concept_results.append({**c, "hits": hits, "passed": len(missing) == 0, "missing": missing})

    for t in bp["terms"]:
        rx = re.compile(t["pattern"], re.I)
        taught_hit = search_pillar(corpus["TAUGHT"], rx)
        fc_hit = search_pillar(corpus["TERMS"], rx)
        term_results.append({
            **t,
            "taught_hit": taught_hit,
            "flashcard_hit": fc_hit,
            "passed": (taught_hit is not None and fc_hit is not None),
        })

    c_pass = sum(1 for r in concept_results if r["passed"])
    t_pass = sum(1 for r in term_results if r["passed"])
    return {
        "subject": bp["subject"],
        "title": bp["title"],
        "concepts": concept_results,
        "terms": term_results,
        "concepts_passed": c_pass,
        "concepts_total": len(concept_results),
        "terms_passed": t_pass,
        "terms_total": len(term_results),
        "all_passed": (c_pass == len(concept_results) and t_pass == len(term_results)),
    }


def write_reports(results: list[dict]):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    dash_rows = []
    for res in results:
        lines = [
            f"# Coverage Audit Report: {res['title']}\n",
            f"- **Concepts Passed (All 5 Pillars):** `{res['concepts_passed']}/{res['concepts_total']}`",
            f"- **Canonical Terms Passed (`TAUGHT + TERMS`):** `{res['terms_passed']}/{res['terms_total']}`\n",
            "## 5-Pillar Concept Verification Matrix\n",
            "| Code | Standard | Units | TAUGHT | TERMS | PRACTICED | ASSESSED | VERIFIED | Status |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for c in res["concepts"]:
            cells = []
            for p in PILLARS:
                h = c["hits"][p]
                cells.append(f"`{h[0]}#L{h[1]}`" if h else "MISSING")
            st = "PASS" if c["passed"] else f"FAIL ({','.join(c['missing'])})"
            lines.append(
                f"| `{c['code']}` | {c['external_standard']} | `{c['unit_hint']}` | {' | '.join(cells)} | **{st}** |"
            )

        lines.extend([
            "\n## Vocabulary & Command Definitions Check\n",
            "| Term | Taught Evidence | Flashcard Evidence | Status |",
            "|---|---|---|---|",
        ])
        for t in res["terms"]:
            th = f"`{t['taught_hit'][0]}#L{t['taught_hit'][1]}`" if t["taught_hit"] else "MISSING"
            fh = f"`{t['flashcard_hit'][0]}#L{t['flashcard_hit'][1]}`" if t["flashcard_hit"] else "MISSING"
            lines.append(f"| `{t['term']}` | {th} | {fh} | **{'PASS' if t['passed'] else 'FAIL'}** |")

        rep_file = REPORTS_DIR / f"{res['subject']}.md"
        rep_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        dash_rows.append(
            f"| [`{res['subject']}`](./reports/{res['subject']}.md) | {res['title']} | `{res['concepts_passed']}/{res['concepts_total']}` | `{res['terms_passed']}/{res['terms_total']}` | **{'PASS' if res['all_passed'] else 'FAIL'}** |"
        )

    dash = [
        "# Cyber-First Objective 5-Pillar Course Verification Dashboard\n",
        "Automated line-cited audit proving every topic and canonical vocabulary term across our 3 archived blueprints (`26-27ITSecuritySS.pdf`, `shell-bash.pdf`, `cyber-security.pdf`) is **Taught**, **Defined in Flashcards**, **Practiced**, **Assessed**, and **Verified**.\n",
        "| Blueprint Track | Coverage Scope | Concepts (5-Pillar) | Canonical Terms | Status |",
        "|---|---|---|---|---|",
        *dash_rows,
        "\nRe-run anytime cleanly with `python3 tools/verify_course_coverage.py --all --strict --generate-reports`.\n",
    ]
    DASHBOARD_PATH.write_text("\n".join(dash), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Cyber-First 5-Pillar Course Coverage Auditor")
    parser.add_argument("--all", action="store_true", help="Audit all blueprints")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on any missing pillar")
    parser.add_argument("--generate-reports", action="store_true", help="Write Markdown citation reports & dashboard")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    args = parser.parse_args()

    bps = sorted(BLUEPRINTS_DIR.glob("*.json"))
    if not bps:
        print(f"ERROR: No JSON blueprints found in {BLUEPRINTS_DIR}", file=sys.stderr)
        sys.exit(2)

    corpus = index_corpus()
    results = [audit_blueprint(bp, corpus) for bp in bps]
    if args.generate_reports:
        write_reports(results)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for res in results:
            print(f"[coverage:{res['subject']}] Concepts {res['concepts_passed']}/{res['concepts_total']} | Terms {res['terms_passed']}/{res['terms_total']} -> {'PASS' if res['all_passed'] else 'FAIL'}")
            for c in res["concepts"]:
                if not c["passed"]:
                    print(f"  MISSING PILLARS [{c['code']}]: {c['missing']}")
            for t in res["terms"]:
                if not t["passed"]:
                    print(f"  MISSING TERM [{t['term']}]: taught={t['taught_hit'] is not None}, fc={t['flashcard_hit'] is not None}")

    if args.strict and not all(r["all_passed"] for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
