# Unit 02 Setup Guide — Operating Systems, Virtualization & Endpoint Hardening

All **Cyber-First Unit 02** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-02
```

## 2. Run Unit 02 Lesson Demos & Red -> Green Labs

```bash
python3 02-Operating-Systems-Virtualization-and-Hardening/01-Windows-Linux-macOS-and-Mobile-OS-Basics/code/lesson_demo.py
bash -n 02-Operating-Systems-Virtualization-and-Hardening/01-Windows-Linux-macOS-and-Mobile-OS-Basics/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-02/test_lab.py -v
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 02
python3 tools/grade.py --unit 02
python3 tools/cert_drill.py --unit 02 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-02/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-02/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
