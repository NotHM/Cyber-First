# Teacher 50-Minute Lesson Plan — Lesson 5.2: Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)

> **Standards:** `RHCSA RH124 U8–9 · Shell-Bash` · **Unit:** Linux Identities, Processes, Services, OpenSSH & Packages

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 05's real-world scenario (**The Rogue UID-0 Account & The Brute-Forced SSH Bastion**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)` (`RHCSA RH124 U8–9 · Shell-Bash`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** ``usermod -aG wheel alice`` -> `Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups.`
- **Misconception Check:** ``SIGTERM (15)` vs `SIGKILL (9)`` -> ``kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
