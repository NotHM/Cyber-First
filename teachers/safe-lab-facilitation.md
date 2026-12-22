# Safe Offline Lab & Rules of Engagement (RoE) Facilitation Guide

- **Zero Live-Target Scanning:** Instruct students explicitly on Day 1 of every semester that running `nmap`, `hping`, brute-force wordlists, or packet sniffers against school networks, peers, or public websites is strictly forbidden and violates [`0-documentation/lab-safety-and-ethics-charter.md`](../0-documentation/lab-safety-and-ethics-charter.md).
- **Deterministic Offline Isolation:** All `Cyber-First` student labs run inside temporary sandbox folders (`mktemp -d` / `tempfile.TemporaryDirectory()`) using synthetic log streams, mock topology graphs, and local loopback/simulated state tables.
- **Hardware Lab Sign-Off (`Unit 01`–`02`):** Verify ESD wrist straps, unplugged AC mains, and zero sealed-PSU disassembly before physical build labs.
