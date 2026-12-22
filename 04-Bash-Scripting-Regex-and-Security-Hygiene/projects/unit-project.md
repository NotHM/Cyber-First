# Unit 04 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Unit:** Bash Scripting, Regular Expressions, Debugging & Security Hygiene  
> **Target Starter File:** [0-student_files/projects/unit-04/project_starter.py](../../0-student_files/projects/unit-04/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-04/test_project.py)

## 1. Mission Brief

An unquoted `rm -rf $BUILD_DIR/*` runs with an empty variable and targets `/`, while a naive log script grabs `192.168.1.999` or drops spaces in filenames. Today you bulletproof Bash scripts with `set -euo pipefail`, `trap`, arrays, functions, Extended Regex, and foundational CIA/password hygiene.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-04/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-04/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-04/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 04`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
