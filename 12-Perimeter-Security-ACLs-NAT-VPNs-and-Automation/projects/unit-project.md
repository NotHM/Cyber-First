# Unit 12 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Unit:** Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation  
> **Target Starter File:** [0-student_files/projects/unit-12/project_starter.py](../../0-student_files/projects/unit-12/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-12/test_project.py)

## 1. Mission Brief

An engineer adds `DENY attacker_ip 443` to the bottom of a border Extended ACL, unaware that line 1 already contains `PERMIT ANY -> Web_Subnet 443`—while internal core switches broadcast `SNMP public` read/write community strings across unsegmented links! Today you master top-down ACL logic and shadow detection, NAT/PAT overload, Site-to-Site IPsec VPNs, QoS DSCP marking, SNMPv3/Syslog telemetry, and declarative REST network automation.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-12/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-12/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-12/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 12`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
