# Repository Standards & Curriculum Blueprint (`Units 01–16` · `80` Lessons — `5` Per Unit)

This document defines how **Cyber-First** is engineered as an open-source **2-Year High School CTE IT Security (`CIP 11.1999.00`) & Community College Dual-Enrollment (`ITS/CIS 101–202`, 900-hour) curriculum** (plus an **18-Week / 90-Day Core Fast-Track**), uniting **Shell/Bash automation**, **Python 3 security engineering**, **CompTIA ITF+/Tech+ (`FC0-U61`/`U71`)**, **CompTIA A+ (`220-1101/1102`/`1201/1202`)**, **Red Hat RHCSA (`EX200` `RH124`/`RH134`)**, **Cisco CCNA (`200-301`)**, **CompTIA Security+ (`SY0-601`/`SY0-701`)**, **EC-Council Ethical Hacking Essentials (`112-52` & NICE KSAs)**, and **`roadmap.sh` Cyber Security & Shell/Bash** depth.

---

## 1. Repository Architecture

```text
Cyber-First/
├── README.md                                  # 2-Year Book & Course Landing Page, Portals, Roadmap & TOC
├── STANDARDS.md                               # Authoring rules, file blueprint & automated QA standards
├── AGENTS.md                                  # District-independent, safe-lab & pedagogy guardrails
├── roadmap.md                                 # 2-Year (4-Sem ITS/CIS 101–202) + 18-Week Fast-Track + Full Crosswalk
├── CyberFirstRoadmap.svg                      # Visual 16-unit 4-semester progression roadmap
├── logo.svg                                   # Cyber-First identity badge
├── Makefile                                   # One-command verify, grade, books, audiobooks, drills & coverage targets
├── pyproject.toml                             # Zero-dep Python toolchain config
├── LICENSE                                    # MIT open-source license
├── students/                                  # 100% Free Forever Student Portal (Setup, RoE Safety, Cert Routes, Study Toolkit)
├── teachers/                                  # Teacher Portal (Quickstart, Socratic & Bug-Hunt Playbook, Safe Lab Rules)
├── certifications/                            # 8 Self-Paced Certification Tracks (ITF+, A+, Bash, RHCSA, CCNA, Sec+, EHE, Roadmap-Cyber)
├── books/                                     # books.config.json, PUBLISHING.md, SVG covers (Vol 1–4) & 17 single-source manuscripts
├── audiobooks/                                # audiobooks.config.json, README.md & spoken-word audio guide
├── tools/
│   ├── verify.py                              # Master QA verification harness (Python, Bash, Red->Green TDD, Spoilers, Kahoots, Certs, Books, Audio, Links)
│   ├── grade.py                               # Automated Red -> Green Python + Bash TDD gradebook (16 units / 1,600 pts)
│   ├── check_handwritten.py                   # Paper-first -> machine-verified handwritten subnet/ACL/CLI verifier
│   ├── handwritten_specs/                     # Instructor handwritten verification specs (`unit_01_spec.py` .. `unit_16_spec.py`)
│   ├── cert_drill.py                          # Self-paced CLI certification drill engine across 8 tracks
│   ├── flashcard_drill.py                     # Leitner spaced-repetition CLI flashcard trainer across all 96 decks
│   ├── build_books.py                         # Zero-dep compiler for 4 Student Books, 4 Teacher's Editions, EPUB 3.0 & Workbooks
│   ├── build_audiobooks.py                    # Zero-dep spoken-word audiobook validator & compiler (MP3/M4B)
│   ├── build_student_audio.py                 # Interactive pause-and-think student audio lab coach compiler/validator
│   └── verify_course_coverage.py              # Objective 5-pillar external-standard coverage verifier across all 3 PDFs & 8 tracks
├── 0-documentation/
│   ├── reference/                             # Archived 26-27ITSecuritySS.pdf, cyber-security.pdf, shell-bash.pdf & audit README
│   ├── cte-scope-and-sequence.md              # 2-Year (900-Hr / 4-Sem ITS/CIS 101–202) Scope & Sequence
│   ├── blooms-and-engagement-framework.md     # Revised Bloom's L1–L6, 10 Engagement Rules, SMART Goals & Hake's g
│   ├── lab-safety-and-ethics-charter.md       # Ethical Rules of Engagement (RoE), Offline Sandbox Charter & OSHA/ESD/EPA Safety
│   ├── handwritten-workflow.md                # Paper-First (Binary/VLSM/ACL/Bash-Trace) -> Code Verification Guide
│   ├── standards-master-tracker.md & .csv     # Complete crosswalk (Scope & Sequence + Shell/Bash + Cyber Security + ADE NetSec + ProfSkills)
│   └── course-verification/                   # JSON blueprints + objective line-cited verification reports
├── 0-student_files/                           # 100% Zero-Spoiler Student Starters & Red -> Green Bash + Python TDD Suites
│   ├── README.md                              # Student TDD & Bash Lab Workflow Guide
│   ├── SYNTAX_AND_RUN_HANDBOOK.md             # Plain-English Bash, Python, Subnetting, ACL & Error Reference
│   ├── unit-01/ ... unit-16/                  # STUDENT_WALKTHROUGH.md, lab.py, test_lab.py, lab.sh, test_bash_lab.sh, handwritten_check.py
│   └── projects/unit-01/ ... unit-16/         # project_starter.py, test_project.py
└── 01-Computing-Foundations-Hardware-and-Safety/ ... 16-Risk-Governance-Compliance-and-Capstone/
```

---

## 2. Standard Unit & Lesson Blueprint (`Units 01–16` · `80` Lessons)

Every unit maintains **5 synchronized lessons**:
- **Lessons `.1`–`.3`:** Core Concepts, Systems/Networking/Security Engineering, Bash & Python Labs
- **Lesson `.4`:** Review, Vocabulary Terms, Tiered Bug Hunt (`:::bug-hunt`) & Standards Check
- **Lesson `.5`:** Multi-Case Applied Studio Projects (`case1`–`case4`) & Demo Day

### Unit-Level Files (`XX-Unit-Name/`)
```text
XX-Unit-Name/
├── readme.md                      # Long-form Medium-style textbook chapter (>= 150 lines)
├── setup-guide.md                 # Offline workstation/CLI setup standard & error triage
├── unit-guide.md                  # Pacing, Cert/ADE/Roadmap matrix, >=5 Student + >=5 Teacher SMART Goals, Bloom's L1–L6
├── handwritten/
│   └── handwritten-worksheet.md   # Photocopiable paper-first binary/subnetting/ACL/Bash-trace sheet (zero spoilers)
├── flashcards/
│   ├── unit-flashcards.md         # Master unit flashcard deck (>= 24 cards w/ Bloom's & Standard tags)
│   └── unit-flashcards.csv        # Anki/Quizlet CSV: Front,Back,Bloom,Standard,Topic
├── audiobook/
│   ├── README.md                  # Audio companion metadata & listening tips
│   └── unit-XX-audiobook-script.md# Spoken-word episode script ([PAUSE 2s] cues, zero raw code dumps)
├── evaluations/
│   ├── pre-unit-eval.md           # Day 1 Baseline Diagnostic (zero spoilers)
│   ├── post-unit-eval.md          # Final Day Summative Evaluation (zero spoilers)
│   └── eval-answer-key.md         # Teacher keys, Bloom's tags & Hake's g tracker
├── quizzes/
│   ├── quiz-1-concepts.md         # Quiz 1: Bloom's L1–L2 (>= 75% Cert-aligned key)
│   ├── quiz-1-kahoot.csv          # Kahoot CSV (7 cols, Q <= 120 chars, A1–A4 <= 75 chars)
│   ├── quiz-2-application.md      # Quiz 2: Bloom's L3–L5 (>= 75% Cert-aligned key)
│   ├── quiz-2-kahoot.csv          # Kahoot CSV
│   ├── unit-test-50.md            # Summative 50-Question Mastery Exam (zero spoilers)
│   ├── unit-test-50-answer-key.md # Teacher Key Q1–Q50 w/ Bloom's tier, >= 75% Cert tag (38+/50) & rationales
│   └── unit-test-50-kahoot.csv    # 50-row Kahoot import CSV
└── projects/
    ├── unit-project.md            # Authentic L5–L6 Unit Project prompt & deliverables (zero spoilers)
    ├── applied-projects-catalog.md# 4-Case Applied Choice Board (Blue-Team, Ops/Linux, Automation, Governance/IR)
    └── project-rubric.md          # Teacher 4-tier 100-pt rubric & CTE Professional Skills evaluation
```

### Lesson-Level Files (`XX-Unit-Name/01..05-Lesson-Name/`)
```text
0N-Lesson-Name/
├── readme.md                      # Book reading mapped to standards + line-by-line Bash/Python breakdown
├── lesson-plan.md                 # Teacher 50-min plan: Hook, SMART goals, Bloom's L1–L6, CFU table & answer keys
├── student-lesson.md              # Solution-free worksheet (Parts A–D, Paper/CLI drills, Study links & SMART checkboxes)
├── pre-lesson-eval.md             # 4-min Pre-Lesson Diagnostic Quiz (zero spoilers)
├── post-lesson-eval.md            # 5-min Post-Lesson Exit Quiz (zero spoilers)
├── flashcards.md                  # Lesson flashcards (>= 8 cards w/ Bloom's & Standard tags)
├── flashcards.csv                 # Anki/Quizlet CSV: Front,Back,Bloom,Standard,Topic
├── slides/
│   └── slides.md                  # Reveal.js deck teaching concepts & code line-by-line w/ Bloom's badges
└── code/
    ├── lesson_demo.py             # Runnable Python 3 reference module (passes python3 execution)
    └── lesson_demo.sh             # Runnable Bash reference script (passes bash -n & isolated sandbox execution)
```

---

## 3. Authoring & Verification Rules (Enforced by `tools/verify.py`)

1. **Zero Student Spoiling:** `student-lesson.md`, `pre-lesson-eval.md`, `post-lesson-eval.md`, `evaluations/pre-unit-eval.md`, `evaluations/post-unit-eval.md`, `quizzes/unit-test-50.md`, `projects/unit-project.md`, `handwritten/handwritten-worksheet.md`, `STUDENT_WALKTHROUGH.md`, and `0-student_files/` MUST NEVER contain answer keys or completed solutions.
2. **Real Verified Polyglot Code (`Bash` + `Python 3`):**
   - All `80` `code/lesson_demo.py` and `16` `code/unit_solutions.py` files must compile and pass execution with zero external dependencies.
   - All `80` `code/lesson_demo.sh`, `16` `code/unit_solutions.sh`, and `0-student_files/unit-XX/*.sh` files must pass `bash -n`.
   - Every student `0-student_files/unit-XX/lab.py` and `projects/unit-XX/project_starter.py` MUST fail cleanly (`RED` with `NotImplementedError`) against `test_lab.py` / `test_project.py`, while the unit's teacher reference solution passes 100% (`GREEN`).
   - Every student `0-student_files/unit-XX/lab.sh` MUST fail cleanly (`RED`) against `test_bash_lab.sh`, while the teacher `unit_solutions.sh` passes 100% (`GREEN`).
3. **Trackable SMART Goals:** Every `unit-guide.md` (`01–16`) MUST include `>= 5` Student and `>= 5` Teacher checkboxed (`- [ ]`) SMART goals; every `lesson-plan.md` and `student-lesson.md` includes lesson SMART checkboxes.
4. **Explicit Bloom's Tagging:** Every objective, worksheet part, flashcard, quiz item, evaluation item, and rubric row specifies its Revised Bloom's tier (`L1 Remember`–`L6 Create`).
5. **`>= 75%` 8-Certification Quiz Alignment:** Every `quiz-1-concepts.md`, `quiz-2-application.md`, and `unit-test-50-answer-key.md` tags `>= 75%` (`>= 38/50` on the 50-Q exam) with `Cert: <TOKEN>` from `{CompTIA-ITF+, CompTIA-A+, Shell-Bash, RHCSA, CCNA, CompTIA-Sec+, EC-Council-EHE, Roadmap-Cyber}`.
6. **Kahoot Schema Compliance:** All `48` `*-kahoot.csv` files match Kahoot limits (`Question <= 120 chars`, `Answer 1..4 <= 75 chars`, exact 7 columns, valid timer `5/10/20/30/60/90/120/240`, correct answer `1–4`).
7. **Flashcards Everywhere (`96` Decks):** Every unit (`16`) and every lesson (`80`) provides both `.md` and Anki/Quizlet `.csv` flashcards.
8. **Single-Source Books & Audiobooks:** All `17` manuscripts (`books/manuscripts/vol-01..04/`) compile into zero-spoiler Student Editions, Socratic Teacher's Editions, EPUB 3.0s, and Photocopiable Workbooks; all `16` audiobook scripts have zero raw code/LaTeX dumps and include `[PAUSE]` cues.
9. **District Independence & Safe-Lab Compliance:** Zero proprietary school/district names and zero destructive or external-network exploit code.
10. **Relative Links Only:** All internal Markdown links resolve cleanly offline.
