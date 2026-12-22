# Teacher 50-Minute Lesson Plan — Lesson 10.3: WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense

> **Standards:** `CCNA SRWE U12–U13` · **Unit:** Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 10's real-world scenario (**The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `WLAN Architecture (AP/WLC/CAPWAP), WPA3-SAE/802.1X & Evil Twin Defense` (`CCNA SRWE U12–U13`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `DHCP Snooping Trust Boundary` -> `Access ports stay **untrusted** (blocks DHCP Server Offers); ONLY router/DHCP server uplinks are `trusted`.`
- **Misconception Check:** `Dynamic ARP Inspection (DAI)` -> `Drops forged gratuitous/reply ARP frames whose IP-to-MAC does not match the DHCP Snooping binding table.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
