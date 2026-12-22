# Unit 13 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202B · Year 2 Semester 2 · **Unit:** Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI  
> **Target Starter File:** [0-student_files/projects/unit-13/project_starter.py](../../0-student_files/projects/unit-13/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-13/test_project.py)

## 1. Mission Brief

Once an attacker phished a single VPN password on an older castle-and-moat LAN, every internal server trusted them blindly—and worse, the internal portal hashed passwords with unsalted SHA-1 while an expired TLS certificate triggered browser warnings staff clicked straight past. Today you engineer Zero Trust Policy Decision Points, Kerberos/SAML/OIDC federation, salted PBKDF2/Argon2 hashing, and full X.509/PKI trust verification.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-13/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-13/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-13/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 13`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
