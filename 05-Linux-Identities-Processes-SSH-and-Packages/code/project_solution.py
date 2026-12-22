"""Unit 05 Capstone Solution — Linux Host & SSH Bastion Baseline Verifier."""


def verify_linux_bastion(passwd_lines: list[str], sshd_text: str, unit_lines: list[str]) -> dict[str, object]:
    rogue_uid0 = []
    for line in passwd_lines:
        cols = line.strip().split(":")
        if len(cols) == 7 and int(cols[2]) == 0 and cols[0] != "root":
            rogue_uid0.append(cols[0])
    settings = {}
    for line in sshd_text.splitlines():
        s = line.strip()
        if s and not s.startswith("#") and len(s.split(None, 1)) == 2:
            k, v = s.split(None, 1)
            settings[k.lower()] = v.strip().lower()
    ssh_ok = settings.get("permitrootlogin") == "no" and settings.get("passwordauthentication") == "no"
    failed_svcs = [l.split()[0] for l in unit_lines if len(l.split()) >= 4 and l.split()[2] == "failed"]
    return {"compliant": not rogue_uid0 and ssh_ok and not failed_svcs, "rogue_uid0": rogue_uid0, "ssh_ok": ssh_ok, "failed_svcs": failed_svcs}
