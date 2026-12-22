# Unit 10 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Unit:** Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs  
> **Target Starter File:** [0-student_files/projects/unit-10/project_starter.py](../../0-student_files/projects/unit-10/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-10/test_project.py)

## 1. Mission Brief

Ten minutes before all-hands, laptops in the main lobby suddenly lose internet—while an unassuming USB-powered access point broadcasts `CorpWiFi` with no encryption, handing out rogue DHCP leases that point every browser through an attacker's sniffing gateway! Today you engineer resilient DHCP/SLAAC addressing, HSRP redundant gateways, Switch Port Security + DHCP Snooping + DAI, and WPA3-SAE wireless defenses.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-10/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-10/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-10/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 10`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
