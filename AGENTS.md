# Cyber-First Curriculum Engineering, Safety & Pedagogy Rules

## 1. Institution-Agnostic & District-Independent Guardrails
- Keep all curriculum, documentation, labs, code, SVGs, calendars, and assessments **100% vendor-agnostic and district-independent** (`High School CTE IT Security CIP 11.1999.00` & `Community College Dual-Enrollment ITS/CIS 101–202`).
- Never copy or cite specific local school districts, proprietary campus names, or third-party commercial courseware vendor branding as mandatory requirements (treat all references as open technical standards: CompTIA ITF+/Tech+, A+, Security+, Red Hat RHCSA `EX200`, Cisco CCNA `200-301`, EC-Council EHE `112-52` / NICE KSAs, `roadmap.sh` Cyber Security & Shell/Bash).
- Never use raw `youtube.com/watch?v=` URLs; use evergreen channel/playlist links, `youtube.com/results?search_query=...`, or official docs links.

## 2. Safe, Offline-Deterministic & Ethical Lab Rules (Zero Harm Charter)
- **Strict Sandbox Execution:** Every Bash script (`*.sh`) and Python 3 engine/test (`*.py`) MUST run **100% deterministically offline** inside isolated temporary directories (`tempfile.TemporaryDirectory()` / `mktemp -d`), with **zero network sockets to external hosts**, **zero privileged root mutations**, and **zero destructive commands** on host systems.
- **Authorization & Rules of Engagement (RoE) First:** Defensive, diagnostic, and ethical hacking labs (`Units 13–16`) teach scanning, log triage, password auditing, and hardening solely via **authorized synthetic logs, offline topology/packet simulators, and local sandbox fixtures** — never supply live exploit payloads against third-party systems or unconsented targets.
- **Physical & Environmental Safety (`Unit 01`):** Hardware and workstation labs enforce ESD wrist-strap grounding, capacitor-discharge lockouts (never opening sealed PSUs/CRTs), and EPA-compliant lithium-ion battery and R2/e-Stewards e-waste disposal.

## 3. Dual-Audience Zero-Spoiler Separation
- Student-facing materials (`0-student_files/`, `student-lesson.md`, `pre-lesson-eval.md`, `post-lesson-eval.md`, `evaluations/pre-unit-eval.md`, `evaluations/post-unit-eval.md`, `quizzes/unit-test-50.md`, `projects/unit-project.md`, `handwritten/handwritten-worksheet.md`) MUST NEVER contain answer keys, completed `TODO` implementations, or teacher coaching notes.
- All answer keys, grading rubrics, Socratic coaching scripts (`:::teacher`), and verified Python/Bash reference implementations live strictly in `lesson-plan.md`, `evaluations/eval-answer-key.md`, `quizzes/quiz-*.md`, `quizzes/unit-test-50-answer-key.md`, `projects/project-rubric.md`, `code/`, and `books/manuscripts/` inside `:::teacher` blocks (which `tools/build_books.py --edition student` automatically strips!).

## 4. Hands-On Polyglot Stack (`Bash` + `Python 3`)
- **Bash (`bash` / POSIX CLI):** Primary shell environment for file permissions, pipelines (`|`, `>`, `2>&1`), text processing (`grep`, `sed`, `awk`, `cut`, `tr`, `sort`, `uniq`), strict scripting (`set -euo pipefail`, `trap`), regex, and host/log auditing (`Units 01–16`). Every `.sh` file must pass `bash -n`.
- **Python 3 (`unittest`, pure stdlib):** Primary security automation, packet/ACL/subnet/SIEM/crypto/risk simulation, and automated Red -> Green TDD gradebook engine (`tools/grade.py`) with **zero external third-party dependencies**.

## 5. Single-Source Books, Bug Hunts, Paper-First Drills & Verification Gate
- Single-source book manuscripts (`books/manuscripts/vol-01..04/`) compile cleanly into both zero-spoiler **Student Editions** and Socratic **Teacher's Editions** using balanced `:::meme`, `:::hand-and-proof`, `:::bug-hunt`, `:::metacognition`, and `:::teacher` directives.
- After any curriculum or tooling edit, run `python3 tools/verify.py --full` (verifying Python syntax, `bash -n`, Red -> Green dual validation of all student labs/projects against reference solutions, zero spoilers, 48 Kahoot CSVs, `>= 75%` 8-cert alignment, 96 flashcard decks, SMART goals, handwritten checks, 17 book manuscripts, 16 audiobook scripts, course coverage, and relative links).
