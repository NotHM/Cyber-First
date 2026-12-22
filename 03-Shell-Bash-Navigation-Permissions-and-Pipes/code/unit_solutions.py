"""Unit 03 Reference Solution — POSIX Octal Permissions, Precedence & Pipelines."""

from collections import Counter


def symbolic_to_octal(perm: str) -> str:
    s = perm.strip()
    if len(s) == 10:
        s = s[1:]
    if len(s) != 9:
        raise ValueError(f"Expected 9 or 10 chars, got {perm!r}")
    special = 0
    digits = []
    for idx, bit in enumerate((4, 2, 1)):
        triad = s[idx * 3 : idx * 3 + 3]
        val = 0
        if triad[0] == "r":
            val += 4
        elif triad[0] != "-":
            raise ValueError(f"Invalid read char in {triad}")
        if triad[1] == "w":
            val += 2
        elif triad[1] != "-":
            raise ValueError(f"Invalid write char in {triad}")
        x = triad[2]
        if x == "x":
            val += 1
        elif x in ("s", "t"):
            val += 1
            special += bit
        elif x in ("S", "T"):
            special += bit
        elif x != "-":
            raise ValueError(f"Invalid exec char in {triad}")
        digits.append(str(val))
    return f"{special}{''.join(digits)}"


def check_posix_access(
    file_owner: str,
    file_group: str,
    mode_octal: str,
    actor_user: str,
    actor_groups: list[str],
    action: str,
) -> bool:
    act_map = {"r": 4, "w": 2, "x": 1}
    if action not in act_map:
        raise ValueError(f"Invalid action: {action}")
    if actor_user == "root":
        return True
    mode = mode_octal.strip().zfill(4)[-3:]
    u, g, o = int(mode[0]), int(mode[1]), int(mode[2])
    need = act_map[action]
    if actor_user == file_owner:
        return bool(u & need)
    if file_group in actor_groups:
        return bool(g & need)
    return bool(o & need)


def normalize_posix_path(cwd: str, target: str) -> str:
    base = target if target.startswith("/") else f"{cwd.rstrip('/')}/{target}"
    parts: list[str] = []
    for seg in base.split("/"):
        if not seg or seg == ".":
            continue
        if seg == "..":
            if parts:
                parts.pop()
        else:
            parts.append(seg)
    return "/" + "/".join(parts)


def simulate_log_pipeline(lines: list[str], keyword: str, field_index: int) -> list[tuple[str, int]]:
    counts: Counter[str] = Counter()
    for line in lines:
        if keyword in line:
            cols = line.split()
            if 0 <= field_index < len(cols):
                counts[cols[field_index]] += 1
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))
