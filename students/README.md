# Cyber-First — Student Start-Here Hub

Welcome to **Cyber-First**—an open-source, hands-on **IT Security, Linux/Bash, Networking, and Cyber Defense** curriculum spanning **Units 01–16 (80 Lessons)**! You need **zero prior terminal or coding experience** on Day 1.

> **100% Free Forever Promise:** Every textbook chapter, Bash & Python TDD starter lab, paper-first worksheet, flashcard deck, audiobook script, and certification study roadmap in **Cyber-First** is free forever with zero account lock-in.

---

## 1. Your 4 Essential Day-1 Guides

1. **Read First — Book 1 Orientation Chapter:** [`books/manuscripts/vol-01/ch-00-orientation.md`](../books/manuscripts/vol-01/ch-00-orientation.md) — Why systems & shell fluency come first, how our lab sandbox works safely, and your first win on Day 1.
2. **Day-1 Setup & Terminal Guide:** [`setup-and-orientation.md`](./setup-and-orientation.md) — Verify `bash`, `python3`, and Git on macOS, Linux, WSL2, or zero-install cloud sandboxes.
3. **Study, Paper-First & Debugging Toolkit:** [`study-and-lab-toolkit.md`](./study-and-lab-toolkit.md) — Paper-first subnetting/ACL sheets, Bug Journals, Leitner flashcards, and PRIMM CLI prediction habits.
4. **8-Certification Career Routes:** [`certification-routes.md`](./certification-routes.md) — Map your Units `01–16` work directly to CompTIA ITF+/Tech+, A+, Shell/Bash, RHCSA, CCNA, Security+, and Ethical Hacking Essentials.

---

## 2. Everyday Lab Bookmarks

- **Zero-Spoiler Lab Workspace (`0-student_files/`):** [`0-student_files/README.md`](../0-student_files/README.md)
- **Bash & Python Command Cheat Sheet:** [`0-student_files/SYNTAX_AND_RUN_HANDBOOK.md`](../0-student_files/SYNTAX_AND_RUN_HANDBOOK.md)
- **Certification Study Guides & CLI Drills:** [`certifications/README.md`](../certifications/README.md)
- **Audio Companions (`Unit 01–16`):** [`audiobooks/README.md`](../audiobooks/README.md)
- **Safety & Ethical Rules of Engagement (RoE):** [`0-documentation/lab-safety-and-ethics-charter.md`](../0-documentation/lab-safety-and-ethics-charter.md)

---

## 3. Your 6 Everyday Commands (Run from Repository Root)

```bash
# 1. Run Unit 01 Python tests (watch RED flip to GREEN!)
python3 -m unittest 0-student_files/unit-01/test_lab.py -v

# 2. Run Unit 01 Bash tests inside an isolated temp sandbox
bash 0-student_files/unit-01/test_bash_lab.sh

# 3. Check your live automated gradebook across all 16 units
python3 tools/grade.py --unit 01

# 4. Verify your handwritten paper-first worksheet answers in code
python3 tools/check_handwritten.py --unit 01

# 5. Drill 3-minute spaced-repetition flashcards
python3 tools/flashcard_drill.py --unit 01

# 6. Practice self-paced certification drills
python3 tools/cert_drill.py --exam sec-plus --mode study --count 10
```
