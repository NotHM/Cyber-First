# Unit 09 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Unit:** Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel  
> **Target Starter File:** [0-student_files/projects/unit-09/project_starter.py](../../0-student_files/projects/unit-09/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-09/test_project.py)

## 1. Mission Brief

During campus maintenance, an intern connects two core distribution switches over a dual fiber uplink without configuring Spanning Tree or EtherChannel, while leaving Native VLAN 1 untouched on trunks carrying Guest and Finance traffic. Within 12 seconds, a Layer 2 switching loop pegs every CPU at 100%, and double-tagged 802.1Q frames hop straight into Finance. Today you master VLAN segmentation, Router-on-a-Stick & SVI routing, STP root election, and LACP EtherChannel.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-09/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-09/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-09/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 09`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
