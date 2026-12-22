# Teacher 50-Minute Lesson Plan — Lesson 7.3: Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND

> **Standards:** `CCNA ITN U6–7, U9` · **Unit:** Network Models, Physical Media, Ethernet Switching & ARP/ND

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 07's real-world scenario (**The 180-Meter Copper Drop & The Rogue Gateway MAC**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Data Link Layer, MAC Addresses, Switch CAM Learning, ARP & IPv6 ND` (`CCNA ITN U6–7, U9`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `ARP (Address Resolution Protocol)` -> `Broadcasts `Who has <IP>?` at Layer 2 to map known IPv4 addresses to local 48-bit MAC addresses.`
- **Misconception Check:** `IPv6 Neighbor Discovery (ND)` -> `Uses ICMPv6 multicast Neighbor Solicitation/Advertisement instead of ARP broadcasts (no broadcast storms).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
