# Teacher 50-Minute Lesson Plan — Lesson 12.1: DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT

> **Standards:** `CCNA ENSA U3–U7` · **Unit:** Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 12's real-world scenario (**The Shadowed ACL Hole & The Cleartext SNMPv2 Community Leak**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `DMZ Architecture, Standard/Extended IPv4 ACLs, Shadow Detection & NAT/PAT` (`CCNA ENSA U3–U7`) and execute today's sandbox drill without error.
- [ ] **Teacher Goal:** Conduct 2+ Cold-Call / Think-Pair-Share checks verifying conceptual understanding before lab coding.

## 3. Pacing & Bloom's Progression (`50 min`)

| Block | Time | Activity | Bloom's Tier |
|---|---|---|---|
| Entry Check | `0–5 min` | `pre-lesson-eval.md` baseline diagnostic | `L1 Remember` |
| Direct Concept | `5–18 min` | Walkthrough slides (`slides/slides.md`) + `lesson_demo.py`/`.sh` | `L2 Understand` |
| Paper Drill | `18–30 min` | `student-lesson.md` trace & peer pair review | `L3 Apply` |
| Lab / Triage | `30–45 min` | Guided lab implementation or Bug Hunt analysis | `L4 Analyze` |
| Exit Ticket | `45–50 min` | `post-lesson-eval.md` + rapid Key Review | `L5 Evaluate` |

## 4. Check-For-Understanding Keys

- **Core Focus Check:** `ACL Top-Down First-Match & Implicit Deny` -> `Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible `deny ip any any` at bottom.`
- **Misconception Check:** `Standard vs Extended ACL Numbers & Logic` -> `Standard (`1–99`) filters source IP ONLY (place near destination); Extended (`100–199`) filters src/dst IP, protocol, and L4 ports (place near source).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
