# Unit 08 Setup Guide — IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

All **Cyber-First Unit 08** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-08
```

## 2. Run Unit 08 Lesson Demos & Red -> Green Labs

```bash
python3 08-IPv4-VLSM-IPv6-Transport-and-Applications/01-IPv4-Addressing-CIDR-and-VLSM-Subnetting/code/lesson_demo.py
bash 08-IPv4-VLSM-IPv6-Transport-and-Applications/03-TCP-UDP-Ports-Application-Protocols-and-Hardening/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-08/test_lab.py -v && bash 0-student_files/unit-08/test_bash_lab.sh
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 08
python3 tools/grade.py --unit 08
python3 tools/cert_drill.py --unit 08 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-08/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-08/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
