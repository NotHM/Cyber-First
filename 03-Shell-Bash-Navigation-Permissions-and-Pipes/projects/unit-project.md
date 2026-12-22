# Unit 03 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Unit:** Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes  
> **Target Starter File:** [0-student_files/projects/unit-03/project_starter.py](../../0-student_files/projects/unit-03/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-03/test_project.py)

## 1. Mission Brief

An administrator sets mode `0040` on a report owned by `alice:devs`, assuming Alice can still read it through her group—and locks Alice out while letting Bob read it! Ten minutes later, `auth.log` balloons to 40,000 lines during a brute-force attack. Tonight you master POSIX permissions, streams, and one-line Unix pipelines.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-03/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-03/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-03/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 03`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
