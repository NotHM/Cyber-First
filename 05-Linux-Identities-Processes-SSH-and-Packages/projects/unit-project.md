# Unit 05 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Unit:** Linux Identities, Processes, Services, OpenSSH & Packages  
> **Target Starter File:** [0-student_files/projects/unit-05/project_starter.py](../../0-student_files/projects/unit-05/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-05/test_project.py)

## 1. Mission Brief

During a morning audit on an enterprise Red Hat server, `top` shows an unknown process pegged at 96% CPU, `sshd` logs 14,000 failed root password guesses overnight, and `/etc/passwd` reveals a hidden `backdoor` user with UID `0`. Today you lock down Linux identities, `systemd` services, OpenSSH keys, `nmcli`, and RPM/DNF packages.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-05/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-05/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-05/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 05`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
