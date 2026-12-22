# Unit 06 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Unit:** Linux Automation, Logging, Storage, SELinux, Firewalld & Containers  
> **Target Starter File:** [0-student_files/projects/unit-06/project_starter.py](../../0-student_files/projects/unit-06/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-06/test_project.py)

## 1. Mission Brief

An engineer moves a custom HTML directory from `/home/dev/site` to `/var/www/html`, opens port 443, and still hits `403 Forbidden`—then reboots the server and discovers `journalctl` wiped every trace of what happened! Today you conquer `cron`/timers, `journald`/NTP forensics, storage/NFS, boot recovery, SELinux contexts, `firewalld`, and rootless containers.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-06/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-06/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-06/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 06`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
