# Unit 14 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Unit:** Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics  
> **Target Starter File:** [0-student_files/projects/unit-14/project_starter.py](../../0-student_files/projects/unit-14/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-14/test_project.py)

## 1. Mission Brief

Within five minutes on a Sunday night, SIEM alerts correlate four failed SSH logins from `203.0.113.88` followed by a successful login as `ops`, an impossible-travel login from overseas 62 seconds later, and a 1.5 GB outbound transfer—while web logs show path-traversal `../../` attempts hitting an unencrypted public S3 staging bucket! Today you engineer OWASP defenses, Cloud S3/IAM controls, Z-score SIEM correlators, MITRE ATT&CK threat hunting, and PICERL Digital Forensics.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-14/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-14/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-14/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 14`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
