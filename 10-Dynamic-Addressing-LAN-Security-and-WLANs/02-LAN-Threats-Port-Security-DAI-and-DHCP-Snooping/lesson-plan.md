# Teacher 50-Minute Lesson Plan — Lesson 10.2: LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection

> **Standards:** `CCNA SRWE U10–U11` · **Unit:** Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 10's real-world scenario (**The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `LAN Threats, Switch Port Security, DHCP Snooping & Dynamic ARP Inspection` (`CCNA SRWE U10–U11`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `HSRP Preemption (`standby 1 preempt`)` -> `Allows a recovered higher-priority router to reclaim the Active gateway role automatically.`
- **Misconception Check:** `CAM Table Overflow Attack` -> `Floods fake source MACs to fill switch memory, forcing the switch into fail-open hub flooding across ports.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
