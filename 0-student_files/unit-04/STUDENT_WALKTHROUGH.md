# Unit 04 Student TDD & Bash Lab Walkthrough (Zero Spoilers)

> **Unit Guide:** [Bash Scripting, Regular Expressions, Debugging & Security Hygiene](../../04-Bash-Scripting-Regex-and-Security-Hygiene/readme.md) · **Handbook:** [SYNTAX_AND_RUN_HANDBOOK.md](../SYNTAX_AND_RUN_HANDBOOK.md)

## Step 1 — Paper First!

Complete [04-Bash-Scripting-Regex-and-Security-Hygiene/handwritten/handwritten-worksheet.md](../../04-Bash-Scripting-Regex-and-Security-Hygiene/handwritten/handwritten-worksheet.md) on paper, then transcribe your manual answers into [handwritten_check.py](./handwritten_check.py) and run:

```bash
python3 tools/check_handwritten.py --unit 04
```

## Step 2 — Run Python TDD Suite (Expect `RED` -> Make It `GREEN`)

1. Run tests right away to verify your initial `RED` (`NotImplementedError`) baseline:
   ```bash
   python3 -m unittest 0-student_files/unit-04/test_lab.py -v
   ```
2. Implement clean pure-Python solutions in [lab.py](./lab.py).
3. Re-run until every test passes (`OK`).

## Step 3 — Run Bash Security & Automation Lab (`RED` -> `GREEN`)

1. Syntax check & run starter test:
   ```bash
   bash -n 0-student_files/unit-04/lab.sh && bash 0-student_files/unit-04/test_bash_lab.sh
   ```
2. Implement the `# TODO:` functions in [lab.sh](./lab.sh) using `set -euo pipefail` and quoted variables.

## Step 4 — Capstone Project & Grade Check

- Complete [0-student_files/projects/unit-04/project_starter.py](../projects/unit-04/project_starter.py) cleanly.
- Run `python3 tools/grade.py --unit 04` to confirm 100/100 before Demo Day!
