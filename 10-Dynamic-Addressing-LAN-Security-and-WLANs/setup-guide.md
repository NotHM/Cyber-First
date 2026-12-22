# Unit 10 Setup Guide — Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

All **Cyber-First Unit 10** labs run 100% locally offline using standard Python 3 (`>= 3.10`) and GNU/POSIX `bash` with zero external packages and zero root privileges required.

## 1. Quick Environment Verification

```bash
python3 --version
bash --version | head -n 1
cd 0-student_files/unit-10
```

## 2. Run Unit 10 Lesson Demos & Red -> Green Labs

```bash
python3 10-Dynamic-Addressing-LAN-Security-and-WLANs/01-DHCPv4-SLAAC-DHCPv6-and-FHRP-Redundancy/code/lesson_demo.py
bash 10-Dynamic-Addressing-LAN-Security-and-WLANs/03-WLAN-Architecture-WPA3-and-Wireless-Attacks/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-10/test_lab.py -v && bash 0-student_files/unit-10/test_bash_lab.sh
```

## 3. Paper-First & Gradebook Commands

```bash
python3 tools/check_handwritten.py --unit 10
python3 tools/grade.py --unit 10
python3 tools/cert_drill.py --unit 10 --count 10
```

## 4. Common Sandbox Troubleshooting

- **`NotImplementedError` on starter tests:** Expected initial `RED` state in `0-student_files/unit-10/lab.py` before you implement your solution.
- **Bash exit code `2` on `test_bash_lab.sh`:** Expected initial `RED` state in `0-student_files/unit-10/lab.sh`. Complete each `# TODO:` function and keep `set -euo pipefail`.
- **Portable macOS/Linux command differences:** Prefer `mktemp -d` with `trap 'rm -rf "$TMP_DIR"' EXIT` and check `command -v` before assuming GNU-only flags.
