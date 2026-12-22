# Teacher 50-Minute Lesson Plan — Lesson 6.2: Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair

> **Standards:** `RHCSA RH124 U13 · RH134 U3, U7–10` · **Unit:** Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 06's real-world scenario (**The Broken Web Root Context & The Vanished Reboot Logs**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair` (`RHCSA RH124 U13 · RH134 U3, U7–10`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** ``firewall-cmd --permanent --add-service=https`` -> `Writes rule to persistent firewalld zone config; requires `--reload` to take effect.`
- **Misconception Check:** `Persistent `journald` Path` -> `Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
