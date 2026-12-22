# Lab Safety, Ethical Rules of Engagement (RoE) & Hardware Charter

**Cyber-First** operates on a strict **Defense, Verification, and Authorized Practice First** mandate. Every teacher, student, and contributor must uphold these three non-negotiable safety pillars:

---

## 1. Authorized Sandbox & Rules of Engagement (RoE)
1. **Offline & Local Fixtures Only:** Every Bash script, Python module, log parser, ACL engine, vulnerability scanner simulation, and CTF puzzle in `Cyber-First` operates **strictly offline on synthetic local fixtures and isolated temporary directories (`mktemp -d` / `tempfile.TemporaryDirectory()`)**.
2. **Written Authorization Law (`CFAA` / `EC-Council EHE`):** Scanning, probing, sniffing, or attempting authentication against any school, employer, public website, or third-party host without explicit written Rules of Engagement is unethical and illegal. Never test tools against live production networks outside approved isolated cyber ranges.
3. **Responsible Disclosure:** When genuine defects are discovered in authorized software, follow coordinated vulnerability disclosure (report privately to maintainers with reproducible steps, never weaponize or extort).

---

## 2. Physical, Electrical & Environmental Hardware Safety (`Unit 01` · `CompTIA A+`)
1. **Electrostatic Discharge (ESD) Discipline:** Wear a `1 MOhm` current-limiting ESD wrist strap clipped to a grounded mat, touch bare unpainted metal chassis before handling DIMMs/CPUs/motherboards, handle PCBs strictly by edges, and store components in anti-static shielding bags.
2. **High-Voltage Lockout (OSHA):** Unplug AC power and hold the power button for 5 seconds to discharge standby rails before opening a PC case. **NEVER open sealed Power Supply Units (PSUs) or legacy CRT monitors** — internal capacitors store lethal charges even when unplugged.
3. **Lithium-Ion Battery & EPA E-Waste Disposal:** Never puncture, crush, or discard swollen Li-ion laptop/UPS batteries in municipal trash (thermal runaway hazard). Place damaged cells in sand/fire-rated containment and route through EPA-certified battery recyclers; dispose of motherboards, PSUs, and displays exclusively via **R2 / e-Stewards certified e-waste recyclers**.

---

## 3. Data Privacy & Zero-Leakage Hygiene
- **Never commit real credentials, private SSH keys, API tokens, student PII, or production logs** into Git repositories or lab handouts. All examples use RFC 5737 documentation IP blocks (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`), RFC 1918 private blocks (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), and clearly synthetic user/host data.
