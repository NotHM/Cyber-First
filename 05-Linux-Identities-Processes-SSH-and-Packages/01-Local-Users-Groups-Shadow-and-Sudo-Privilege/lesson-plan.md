# Teacher 50-Minute Lesson Plan — Lesson 5.1: Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`

> **Standards:** `RHCSA RH124 U6` · **Unit:** Linux Identities, Processes, Services, OpenSSH & Packages

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 05's real-world scenario (**The Rogue UID-0 Account & The Brute-Forced SSH Bastion**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`` (`RHCSA RH124 U6`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** ``/etc/passwd` vs `/etc/shadow`` -> ``/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only.`
- **Misconception Check:** `UID 0 Meaning` -> `User ID 0 always represents the Linux superuser (root) regardless of username string.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
