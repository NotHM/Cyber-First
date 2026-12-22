# Unit 12 Setup Guide — Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

All **Cyber-First Unit 12** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-12
```

## 2. Run Unit 12 Lesson Demos & Red -> Green Labs

```bash
python3 12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/01-DMZ-Segmentation-IPv4-ACLs-and-NAT-PAT/code/lesson_demo.py
bash 12-Perimeter-Security-ACLs-NAT-VPNs-and-Automation/02-WAN-VPNs-IPsec-QoS-and-Network-Telemetry/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-12/test_lab.py -v && bash 0-student_files/unit-12/test_bash_lab.sh
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 12
python3 tools/grade.py --unit 12
python3 tools/cert_drill.py --unit 12 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-12/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-12/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
