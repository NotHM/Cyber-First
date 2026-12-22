# Unit 08 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Unit:** IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols  
> **Target Starter File:** [0-student_files/projects/unit-08/project_starter.py](../../0-student_files/projects/unit-08/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-08/test_project.py)

## 1. Mission Brief

Two branches get assigned overlapping `/24` blocks and drop half their traffic, while every workstation on Floor 3 suddenly shows `169.254.x.x`! Today you master binary CIDR masks, largest-first VLSM subnetting, IPv6 addressing, TCP vs UDP transport, IANA ports, and DNS/DHCP/HTTP/NAS/SAN fundamentals.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-08/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-08/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-08/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 08`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
