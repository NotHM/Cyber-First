# Unit 07 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Unit:** Network Models, Physical Media, Ethernet Switching & ARP/ND  
> **Target Starter File:** [0-student_files/projects/unit-07/project_starter.py](../../0-student_files/projects/unit-07/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-07/test_project.py)

## 1. Mission Brief

A technician runs Cat6 copper 180 meters between two buildings and wonders why frames drop nonstop, while an internal switch log shows two completely different MAC addresses claiming the router's gateway IP `10.0.0.1`! Today you master the OSI 7-Layer stack, physical copper/fiber limits, Ethernet switch CAM learning, and ARP spoofing detection.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-07/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-07/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-07/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 07`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
