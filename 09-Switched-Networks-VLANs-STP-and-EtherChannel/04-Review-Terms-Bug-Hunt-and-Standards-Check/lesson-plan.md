# Teacher 50-Minute Lesson Plan — Lesson 9.4: Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

> **Standards:** `CCNA SRWE Review` · **Unit:** Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 09's real-world scenario (**The Native VLAN Leap & The Broadcast Storm Meltdown**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check` (`CCNA SRWE Review`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Why Ethernet Frames Have No TTL` -> `Layer 2 headers lack an IP-style Hop Limit, so physical loops replicate broadcasts exponentially until CPU/link collapse.`
- **Misconception Check:** `EtherChannel (`802.3ad` LACP)` -> `Logically aggregates up to 8 active physical links into one STP port-channel preventing blocking on redundant uplinks.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
