# Teacher 50-Minute Lesson Plan — Lesson 8.2: IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)

> **Standards:** `CCNA ITN U10, U12–13` · **Unit:** IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 08's real-world scenario (**The Overlapping Subnet Collision & The `169.254` Mystery**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)` (`CCNA ITN U10, U12–13`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Wildcard Mask Formula` -> `Bitwise inverse of subnet mask (`255.255.255.255 - mask`, e.g. `/24` -> `0.0.0.255`).`
- **Misconception Check:** `RFC 3021 `/31` Point-to-Point Links` -> `Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in `/30`.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
