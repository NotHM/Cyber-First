# Cyber-First — Spoken-Word Audiobooks & Guided Audio Index (`Units 01–16`)

Every unit ships with a **relatable, story-driven spoken-word audio episode** (`XX-Unit-Name/audiobook/unit-XX-audiobook-script.md`) designed for bus rides, walks, and screen-free review:
- **Zero raw code or LaTeX dumps:** Commands, bitmasks, ACLs, and architectures are narrated in crisp plain English with mental visual sketches.
- **Built-in `[PAUSE 2s]` listening beats** so students can stop and predict before hearing the resolution.
- **Volume-grouped compilation** via `tools/build_audiobooks.py` and pause-and-think coach scripts via `tools/build_student_audio.py`.

## Commands
```bash
python3 tools/build_audiobooks.py --dry-run
python3 tools/build_student_audio.py --dry-run
```
