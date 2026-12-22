# Unit 11 Setup Guide — Routing Architecture, Static/Default Routes & Single-Area OSPFv2

All **Cyber-First Unit 11** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-11
```

## 2. Run Unit 11 Lesson Demos & Red -> Green Labs

```bash
python3 11-Routing-Static-Default-and-Single-Area-OSPFv2/01-Routing-Concepts-Longest-Prefix-and-AD/code/lesson_demo.py
bash 11-Routing-Static-Default-and-Single-Area-OSPFv2/03-Single-Area-OSPFv2-Concepts-and-Configuration/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-11/test_lab.py -v && bash 0-student_files/unit-11/test_bash_lab.sh
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 11
python3 tools/grade.py --unit 11
python3 tools/cert_drill.py --unit 11 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-11/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-11/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
