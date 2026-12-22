# Day-1 Workstation Setup & Terminal Orientation

Every lab in **Cyber-First** runs **100% offline** using only **Bash (`bash`)** and **Python 3 (`python3`)** standard library tools—zero paid cloud accounts, zero brittle external packages, and zero risky host modifications.

---

## 1. Quick Environment Check (`30 Seconds`)

Open your terminal (VS Code integrated terminal `` Ctrl + ` ``, macOS Terminal, Linux terminal, or Windows WSL2 Ubuntu) inside `Cyber-First/` and run:

```bash
bash --version | head -n 2
python3 --version
git --version
```

- **Target versions:** Bash `>= 3.2` (Linux/macOS `bash 5.x` ideal; all repo scripts remain compatible with macOS `bash 3.2+` as well as GNU `bash 5.x`!) and Python `>= 3.10`.
- **No-Install Chromebook / Cloud Option:** Open the repository in **GitHub Codespaces** or any browser Linux container terminal with `bash` and `python3` preinstalled.

---

## 2. How to Read Terminal & Python Errors Without Panic

1. **Read the LAST line first:** Python puts the exact error type (`NotImplementedError`, `ValueError`, `KeyError`) at the bottom. Bash prints `<script>: line <N>: <reason>`.
2. **Check `TODO` vs. Syntax:** If `test_lab.py` prints `NotImplementedError: TODO...`, that is **good news**—your test harness works and is waiting for your implementation!
3. **Use `bash -n <script.sh>` before running:** Checks Bash syntax without executing a single line.
4. **Keep [`SYNTAX_AND_RUN_HANDBOOK.md`](../0-student_files/SYNTAX_AND_RUN_HANDBOOK.md) open** whenever flags like `chmod 2770`, `awk -F: '{print $1}'`, or `ipaddress.ip_network(..., strict=False)` look unfamiliar.
