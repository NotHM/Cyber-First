# Teacher 50-Minute Lesson Plan — Lesson 7.1: Network Topologies, Protocols & OSI vs TCP/IP Encapsulation

> **Standards:** `CCNA ITN U1, U3` · **Unit:** Network Models, Physical Media, Ethernet Switching & ARP/ND

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 07's real-world scenario (**The 180-Meter Copper Drop & The Rogue Gateway MAC**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Network Topologies, Protocols & OSI vs TCP/IP Encapsulation` (`CCNA ITN U1, U3`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `OSI 7 Layers (Bottom-Up)` -> `1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application.`
- **Misconception Check:** `TCP/IP 4 Layers` -> `Network Access, Internet, Transport, Application.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
