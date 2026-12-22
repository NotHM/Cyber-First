# Student Study, Paper-First & Debugging Toolkit

## 1. The Pencil-First Habit (`handwritten-worksheet.md`)
Never jump straight to guessing subnet masks or firewall rules at the keyboard. On paper first:
- Draw place-value bit boxes (`128 64 32 16 8 4 2 1`) for binary/hex and CIDR masks.
- Trace packet headers (`Src IP`, `Dst IP`, `Proto`, `Port`) top-to-bottom across every ordered ACL rule until the **first match** hits.
- Sketch Bash pipeline stages (`cmd1 | cmd2 | cmd3`) as data boxes showing what exits **stdout** vs. **stderr**.
- Transcribe your paper results into `0-student_files/unit-XX/handwritten_check.py` and run `python3 tools/check_handwritten.py --unit XX`.

## 2. PRIMM Cycle for Every Command & Script
1. **P — Predict:** Write what exit code (`0` vs non-zero) and output you expect before running.
2. **R — Run:** Execute the command or test (`python3 -m unittest ...` / `bash ...`).
3. **I — Investigate:** Inspect mismatches using `set -x` (Bash trace) or `-v` (`unittest` verbose).
4. **M — Modify:** Tweak edge cases (empty string, `/31` link, shadowed ACL rule, `0040` POSIX permission).
5. **M — Make:** Apply the pattern inside your Unit Project (`case1`–`case4`).

## 3. Leitner Spaced Repetition (`tools/flashcard_drill.py`)
Memory frees brainpower for troubleshooting:
```bash
python3 tools/flashcard_drill.py --unit 01
python3 tools/flashcard_drill.py --summary
```
Also export `XX-Unit/flashcards/unit-flashcards.csv` directly into **Anki** or **Quizlet**!
