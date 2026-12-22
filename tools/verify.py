#!/usr/bin/env python3
"""
Cyber-First Master Repository QA & Verification Harness (`make verify`)

Runs comprehensive offline checks with zero third-party dependencies:
  [01] Python 3 syntax compile, 80 lesson demos, and 16 Unit + 16 Project RED (starter) vs GREEN (teacher) TDD
  [02] Bash syntax (`bash -n`), 80 lesson .sh demos, and 16 RED (starter) vs GREEN (teacher) Bash labs
  [03] Zero-Spoiler audit across all student-facing worksheets, pre/post evals, 50-Q exams, project briefs & starter files
  [04] All 48 Kahoot CSVs (schema, 7 columns, Q <= 120 chars, A <= 75 chars, valid timer & answer)
  [05] >= 75% Certification tag audit across quizzes & exams + >= 5 Student / >= 5 Teacher SMART goals per unit
  [06] All 96 Flashcard decks (16 Unit master >= 24 cards + 80 Lesson >= 8 cards)
  [07] Single-source Book + EPUB 3.0 compilation (strips :::teacher from student/workbook builds) + Audiobook/Coach checks
  [08] District independence, zero YouTube watch links, 5-Pillar course coverage (`--strict`), and 100% relative Markdown links
"""
from __future__ import annotations

import argparse
import csv
import py_compile
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import grade as grade_mod

VALID_CERTS = {
    "CompTIA-ITF+", "CompTIA-A+", "Shell-Bash", "RHCSA",
    "CCNA", "CompTIA-Sec+", "EC-Council-EHE", "Roadmap-Cyber",
}
SPOILER_RE = re.compile(
    r"(Answer Key|Teacher's Edition Notes|Correct:\s*[A-D]\b|^## Teacher Answer Key)",
    re.I | re.M,
)
DISTRICT_RE = re.compile(r"\b(West-MEC|West\s+MEC|Maricopa|Paradise Valley|PEORIA USD)\b", re.I)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def find_unit_dirs() -> list[Path]:
    return grade_mod.find_unit_dirs()


def check_python(full: bool):
    py_files = [
        p for p in sorted(ROOT.rglob("*.py"))
        if "dist/" not in str(p.relative_to(ROOT)) and "__pycache__" not in str(p)
    ]
    for pf in py_files:
        py_compile.compile(str(pf), doraise=True)

    demos = sorted(p for p in py_files if p.name == "lesson_demo.py")
    if len(demos) != 80:
        raise RuntimeError(f"Expected 80 lesson_demo.py files, found {len(demos)}")
    for d in demos:
        res = subprocess.run([sys.executable, "-B", str(d)], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Demo failed {d.relative_to(ROOT)}:\n{res.stderr}")

    units = find_unit_dirs()
    if len(units) != 16:
        raise RuntimeError(f"Expected 16 units, found {len(units)}")

    # Verify RED on student starters and GREEN on teacher reference solutions
    for u in units:
        red = grade_mod.grade_unit(u, reference=False)
        if red["py_ok"]:
            raise RuntimeError(f"Unit {u.name[:2]} student lab.py passed unexpectedly (possible spoiler leak!)")
        if red["pr_ok"]:
            raise RuntimeError(f"Unit {u.name[:2]} student project_starter.py passed unexpectedly (possible spoiler leak!)")
        green = grade_mod.grade_unit(u, reference=True)
        if not green["py_ok"] or not green["pr_ok"]:
            raise RuntimeError(f"Unit {u.name[:2]} teacher Python/project reference failed:\n{green['msgs']}")

    print(f"[01 python] Compiled {len(py_files)} .py files, ran 80 lesson demos, verified 16x(RED starter / GREEN solution) Py+Proj pairs -> OK")


def check_bash():
    sh_files = [
        p for p in sorted(ROOT.rglob("*.sh"))
        if "dist/" not in str(p.relative_to(ROOT))
    ]
    for sf in sh_files:
        res = subprocess.run(["bash", "-n", str(sf)], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"bash -n failed {sf.relative_to(ROOT)}:\n{res.stderr}")

    demos = sorted(p for p in sh_files if p.name == "lesson_demo.sh")
    if len(demos) != 80:
        raise RuntimeError(f"Expected 80 lesson_demo.sh files, found {len(demos)}")
    for d in demos:
        res = subprocess.run(["bash", str(d)], capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Bash demo failed {d.relative_to(ROOT)}:\n{res.stderr}")

    for u in find_unit_dirs():
        red = grade_mod.grade_unit(u, reference=False)
        if red["sh_ok"]:
            raise RuntimeError(f"Unit {u.name[:2]} student lab.sh passed unexpectedly (possible spoiler leak!)")
        green = grade_mod.grade_unit(u, reference=True)
        if not green["sh_ok"]:
            raise RuntimeError(f"Unit {u.name[:2]} teacher unit_solutions.sh failed:\n{green['msgs']['sh']}")

    print(f"[02 bash] Checked bash -n on {len(sh_files)} scripts, ran 80 lesson demos, verified 16x(RED starter / GREEN solution) Bash labs -> OK")


def check_spoilers():
    targets = []
    for u in find_unit_dirs():
        targets.extend([
            u / "handwritten" / "handwritten-worksheet.md",
            u / "evaluations" / "pre-unit-eval.md",
            u / "evaluations" / "post-unit-eval.md",
            u / "quizzes" / "unit-test-50.md",
            u / "projects" / "unit-project.md",
        ])
        for ls in sorted(u.glob("0*/")):
            targets.extend([
                ls / "student-lesson.md",
                ls / "pre-lesson-eval.md",
                ls / "post-lesson-eval.md",
            ])
        sdir = ROOT / "0-student_files" / f"unit-{u.name[:2]}"
        targets.append(sdir / "STUDENT_WALKTHROUGH.md")

    failures = []
    for tf in targets:
        if not tf.exists():
            failures.append(f"Missing student artifact: {tf.relative_to(ROOT)}")
            continue
        txt = tf.read_text(encoding="utf-8")
        if SPOILER_RE.search(txt):
            failures.append(f"Spoiler leak detected in {tf.relative_to(ROOT)}")
    if failures:
        raise RuntimeError("\n".join(failures))
    print(f"[03 spoilers] Audited {len(targets)} zero-spoiler student/exam files -> OK")


def check_kahoots():
    csvs = sorted(ROOT.glob("[0-1][0-9]-*/quizzes/*-kahoot.csv"))
    if len(csvs) != 48:
        raise RuntimeError(f"Expected 48 Kahoot CSV files, found {len(csvs)}")
    valid_times = {"5", "10", "20", "30", "60", "90", "120", "240"}
    valid_ans = {"1", "2", "3", "4"}
    expected_hdr = ["Question", "Answer 1", "Answer 2", "Answer 3", "Answer 4", "Time limit", "Correct answer"]
    bad_phrase = re.compile(r"(all of the above|none of the above|both a and b)", re.I)

    total_q = 0
    for cf in csvs:
        with cf.open(newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        if not rows or rows[0] != expected_hdr:
            raise RuntimeError(f"{cf.relative_to(ROOT)}: invalid Kahoot header")
        expected_rows = 50 if cf.name == "unit-test-50-kahoot.csv" else 14
        if len(rows) - 1 != expected_rows:
            raise RuntimeError(f"{cf.relative_to(ROOT)}: expected {expected_rows} rows, got {len(rows) - 1}")
        for rno, cols in enumerate(rows[1:], 2):
            total_q += 1
            if len(cols) != 7:
                raise RuntimeError(f"{cf.relative_to(ROOT)} row {rno}: 7 columns expected")
            q, a1, a2, a3, a4, t, ans = cols
            if not q or len(q) > 120:
                raise RuntimeError(f"{cf.relative_to(ROOT)} row {rno}: Q len {len(q)} > 120")
            for ch in (a1, a2, a3, a4):
                if not ch or len(ch) > 75 or bad_phrase.search(ch):
                    raise RuntimeError(f"{cf.relative_to(ROOT)} row {rno}: invalid choice '{ch}' (len={len(ch)})")
            if t not in valid_times or ans not in valid_ans:
                raise RuntimeError(f"{cf.relative_to(ROOT)} row {rno}: bad timer/answer {t}/{ans}")
    print(f"[04 kahoot] Verified 48 Kahoot CSVs ({total_q} rows, <=120 Q, <=75 A, 0 bad phrases) -> OK")


def check_certs_and_smart():
    units = find_unit_dirs()
    for u in units:
        ug = u / "unit-guide.md"
        txt = ug.read_text(encoding="utf-8")
        s_idx, t_idx = txt.find("Student SMART Goals"), txt.find("Teacher SMART Goals")
        if s_idx == -1 or t_idx == -1 or t_idx <= s_idx:
            raise RuntimeError(f"{ug.relative_to(ROOT)} missing Student/Teacher SMART Goals sections")
        s_cnt = len(re.findall(r"^\s*-\s+\[[ xX]\]", txt[s_idx:t_idx], re.M))
        t_cnt = len(re.findall(r"^\s*-\s+\[[ xX]\]", txt[t_idx:txt.find("\n## ", t_idx)], re.M))
        if s_cnt < 5 or t_cnt < 5:
            raise RuntimeError(f"{ug.relative_to(ROOT)} SMART goal counts {s_cnt}/{t_cnt} < 5")

        ek = (u / "quizzes" / "unit-test-50-answer-key.md").read_text(encoding="utf-8")
        cert_matches = re.findall(r"Cert:\s*([A-Za-z0-9_+.-]+)", ek)
        valid_hits = [c for c in cert_matches if c in VALID_CERTS]
        if len(valid_hits) < 38:
            raise RuntimeError(f"{u.name}/quizzes/unit-test-50-answer-key.md: {len(valid_hits)}/50 cert tags (< 38 = 75%)")

        for qf_name in ("quiz-1-concepts.md", "quiz-2-application.md"):
            qt = (u / "quizzes" / qf_name).read_text(encoding="utf-8")
            qm = [c for c in re.findall(r"Cert:\s*([A-Za-z0-9_+.-]+)", qt) if c in VALID_CERTS]
            if len(qm) < 11:
                raise RuntimeError(f"{u.name}/quizzes/{qf_name}: {len(qm)}/14 cert tags (< 11 = 75%)")

        rm = (u / "readme.md").read_text(encoding="utf-8").splitlines()
        if len(rm) < 150:
            raise RuntimeError(f"{u.name}/readme.md has {len(rm)} lines (< 150)")

    print("[05 certs-and-smart] Verified >=5 Student & >=5 Teacher SMART goals, >=75% Cert tags (all exams/quizzes), and >=150-line chapters across 16 units -> OK")


def check_flashcards():
    fcs = sorted(ROOT.glob("[0-1][0-9]-*/flashcards/unit-flashcards.csv")) + sorted(ROOT.glob("[0-1][0-9]-*/0*/flashcards.csv"))
    if len(fcs) != 96:
        raise RuntimeError(f"Expected 96 flashcard decks, found {len(fcs)}")
    total_cards = 0
    for cf in fcs:
        with cf.open(newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        if not rows or rows[0] != ["Front", "Back", "Bloom", "Standard", "Topic"]:
            raise RuntimeError(f"{cf.relative_to(ROOT)}: invalid flashcard CSV header")
        need = 24 if cf.name == "unit-flashcards.csv" else 8
        cnt = len(rows) - 1
        if cnt < need:
            raise RuntimeError(f"{cf.relative_to(ROOT)}: only {cnt} cards (< {need})")
        for idx, r in enumerate(rows[1:], 2):
            if len(r) != 5 or any(not c.strip() for c in r):
                raise RuntimeError(f"{cf.relative_to(ROOT)} row {idx}: empty field")
        total_cards += cnt
    print(f"[06 flashcards] Verified 96 decks ({total_cards} cards) -> OK")


def check_books_and_audio():
    for cmd in (
        [sys.executable, str(TOOLS / "build_books.py"), "--all", "--edition", "both"],
        [sys.executable, str(TOOLS / "build_books.py"), "--workbooks"],
        [sys.executable, str(TOOLS / "build_audiobooks.py"), "--dry-run"],
        [sys.executable, str(TOOLS / "build_student_audio.py"), "--dry-run"],
    ):
        res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Command failed {' '.join(cmd)}:\n{res.stdout}\n{res.stderr}")

    for v in range(1, 5):
        st_html = (ROOT / "dist" / "books" / f"vol-0{v}-student.html").read_text(encoding="utf-8")
        if "Teacher's Edition Notes" in st_html or "cf-teacher" in st_html:
            raise RuntimeError(f"Teacher content leaked into vol-0{v}-student.html!")
        ep_path = ROOT / "dist" / "books" / f"vol-0{v}-student.epub"
        with zipfile.ZipFile(ep_path, "r") as zf:
            if zf.namelist()[0] != "mimetype":
                raise RuntimeError(f"{ep_path.name}: mimetype not first ZIP entry")
            for n in zf.namelist():
                if n.endswith(".xhtml"):
                    xt = zf.read(n).decode("utf-8")
                    if "Teacher's Edition Notes" in xt or "cf-teacher" in xt:
                        raise RuntimeError(f"Teacher content leaked into {ep_path.name}:{n}")
    print("[07 books-and-audio] Compiled Student/Teacher HTML + EPUB 3.0 + Workbooks (0 teacher leaks) & validated 16 audiobooks + 16 coaches -> OK")


def check_ethics_coverage_and_links():
    # District independence & no raw YouTube watch URLs + relative link resolution
    md_files = sorted(
        p for p in ROOT.rglob("*.md")
        if "dist/" not in str(p.relative_to(ROOT))
    )
    bad = []
    links_checked = 0
    for mf in md_files:
        txt = mf.read_text(encoding="utf-8")
        rel_mf = mf.relative_to(ROOT)
        if DISTRICT_RE.search(txt) and not str(rel_mf).startswith("0-documentation/reference/"):
            bad.append(f"Forbidden district name in {rel_mf}")
        if re.search(r"https?://(?:www\.)?youtube\.com/watch\?v=", txt):
            bad.append(f"External YouTube watch URL in {rel_mf}")
        in_code = False
        for lno, ln in enumerate(txt.splitlines(), 1):
            if ln.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for m in MD_LINK_RE.finditer(ln):
                href = m.group(1).strip().split()[0]
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_part = unquote(href.split("#")[0])
                if not target_part:
                    continue
                resolved = (mf.parent / target_part).resolve()
                links_checked += 1
                if not resolved.exists():
                    bad.append(f"Broken relative link in {rel_mf}:{lno} -> {href}")
    if bad:
        raise RuntimeError("\n".join(bad[:30]))

    res = subprocess.run(
        [sys.executable, str(TOOLS / "verify_course_coverage.py"), "--all", "--strict", "--generate-reports"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Course coverage check failed:\n{res.stdout}\n{res.stderr}")
    print(f"[08 hygiene-links-coverage] Checked {len(md_files)} Markdown files ({links_checked} relative links resolved), 0 district leaks, 5-pillar strict coverage PASS -> OK")


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Master Verification Suite")
    parser.add_argument("--full", action="store_true", help="Run full verification suite")
    parser.add_argument("--tests", action="store_true", help="Run Python + Bash code tests only")
    args = parser.parse_args()

    check_python(args.full)
    check_bash()
    if args.tests and not args.full:
        print("Code tests PASSED.")
        return
    check_spoilers()
    check_kahoots()
    check_certs_and_smart()
    check_flashcards()
    check_books_and_audio()
    check_ethics_coverage_and_links()
    print("\nALL CYBER-FIRST QA GATES PASSED (100%).")


if __name__ == "__main__":
    main()
