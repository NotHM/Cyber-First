# Unit 11 Capstone Engineering Project (Zero Spoilers)

> **Course:** ITS/CIS 202A · Year 2 Semester 1 · **Unit:** Routing Architecture, Static/Default Routes & Single-Area OSPFv2  
> **Target Starter File:** [0-student_files/projects/unit-11/project_starter.py](../../0-student_files/projects/unit-11/project_starter.py)  
> **Automated Verification Suite:** [test_project.py](../../0-student_files/projects/unit-11/test_project.py)

## 1. Mission Brief

Backup ISP fiber goes live as a floating static route, yet traffic refuses to fail back cleanly—meanwhile, two core routers configured for Single-Area OSPFv2 stay stuck in `EXSTART` and never exchange routing tables because of a 1400-vs-1500 byte MTU mismatch! Today you master longest-prefix forwarding, Administrative Distance, floating static failover, and Dijkstra Shortest Path First OSPF engineering.

Your capstone artifact demonstrates end-to-end engineering competence by combining offline paper modeling (`handwritten-worksheet.md`), strict Python verification logic (`project_starter.py`), and Bash safety checks (`unit-11/lab.sh`) inside a single auditable submission.

## 2. Deliverable Requirements

1. **Completed Starter Implementation:** Implement all required functions inside `0-student_files/projects/unit-11/project_starter.py` with zero external libraries.
2. **All Tests Green:** Verify locally with `python3 -m unittest 0-student_files/projects/unit-11/test_project.py -v`.
3. **Lab Integration:** Verify companion unit lab tests pass (`python3 tools/grade.py --unit 11`).
4. **Demo Day Defense (`Lesson .5`):** Prepare a 3-minute live walkthrough explaining inputs, failure boundaries, and ethical guardrails.
