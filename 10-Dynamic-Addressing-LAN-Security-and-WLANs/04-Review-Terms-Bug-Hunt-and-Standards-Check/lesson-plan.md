# Teacher 50-Minute Lesson Plan — Lesson 10.4: Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check

> **Standards:** `CCNA SRWE Review` · **Unit:** Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 10's real-world scenario (**The Evil Twin Lobby AP & The Rogue DHCP Gateway Hijack**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Unit 10 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check` (`CCNA SRWE Review`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `WPA3-Enterprise (`802.1X` / RADIUS)` -> `Authenticates every user individually via RADIUS/EAP-TLS certificates rather than sharing one static passphrase.`
- **Misconception Check:** `Protected Management Frames (`PMF / 802.11w`)` -> `Cryptographically signs deauthentication/disassociation management frames, stopping Wi-Fi DoS deauth floods (mandatory in WPA3).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
