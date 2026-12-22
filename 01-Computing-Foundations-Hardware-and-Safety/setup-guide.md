# Unit 01 Setup Guide — Computing Foundations, Data Representation, Hardware & Safety

All **Cyber-First Unit 01** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-01
```

## 2. Run Unit 01 Lesson Demos & Red -> Green Labs

```bash
python3 --version && bash --version | head -n 1
python3 01-Computing-Foundations-Hardware-and-Safety/01-Data-Representation-Binary-Hex-and-Computing/code/lesson_demo.py
bash -n 01-Computing-Foundations-Hardware-and-Safety/01-Data-Representation-Binary-Hex-and-Computing/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-01/test_lab.py -v
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 01
python3 tools/grade.py --unit 01
python3 tools/cert_drill.py --unit 01 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-01/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-01/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
