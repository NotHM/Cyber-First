# Teacher 50-Minute Lesson Plan — Lesson 11.2: IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes

> **Standards:** `CCNA SRWE U15–U16` · **Unit:** Routing Architecture, Static/Default Routes & Single-Area OSPFv2

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 11's real-world scenario (**The Hijacked /24 Override & The Stuck EXSTART OSPF Adjacency**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `IPv4/IPv6 Static, Default (`0.0.0.0/0`, `::/0`), Host & Floating Static Routes` (`CCNA SRWE U15–U16`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `OSPFv2 Type & Multicast Addresses` -> `Link-state interior gateway protocol (AD 110); Hellos use `224.0.0.5` (AllSPFRouters) and DR uses `224.0.0.6`.`
- **Misconception Check:** `OSPF Area 0 (`Backbone`)` -> `Single-area OSPFv2 places all participating routers inside backbone Area `0`.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
