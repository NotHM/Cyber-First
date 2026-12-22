"""Unit 03 Capstone Solution — POSIX Permission & Pipeline Auditor."""


def audit_directory_tree(entries: list[dict]) -> dict[str, list[str]]:
    world_writable, suid_risks, secret_leaks = [], [], []
    for item in entries:
        path = item["path"]
        mode = int(str(item["octal"]).zfill(4), 8)
        is_dir = bool(item.get("is_dir", False))
        other_write = bool(mode & 0o002)
        sticky = bool(mode & 0o1000)
        suid = bool(mode & 0o4000)
        if other_write and (not is_dir or not sticky):
            world_writable.append(path)
        if suid and path not in ("/usr/bin/passwd", "/usr/bin/sudo"):
            suid_risks.append(path)
        if any(k in path for k in ("shadow", ".key", "secret")) and (mode & 0o077):
            secret_leaks.append(path)
    return {
        "world_writable": sorted(world_writable),
        "suid_risks": sorted(suid_risks),
        "secret_leaks": sorted(secret_leaks),
    }
