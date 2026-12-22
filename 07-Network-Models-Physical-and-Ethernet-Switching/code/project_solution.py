"""Unit 07 Capstone Solution — Layer 1-2 Switch Telemetry & ARP Defense Engine."""

from collections import defaultdict


def analyze_l2_segment(events: list[tuple[str, str, str]], arp_entries: list[tuple[str, str]], link_meters: int) -> dict[str, object]:
    medium = "SMF" if link_meters > 550 else ("MMF" if link_meters > 100 else "Cat6a")
    cam = {}
    floods = 0
    for port, src, dst in events:
        cam[src.upper()] = port
        if dst.upper() not in cam or dst.upper() == "FF:FF:FF:FF:FF:FF":
            floods += 1
    seen = defaultdict(set)
    for ip, mac in arp_entries:
        seen[ip].add(mac.upper())
    spoofed = sorted(ip for ip, macs in seen.items() if len(macs) > 1)
    return {"medium": medium, "cam_count": len(cam), "floods": floods, "arp_spoof_ips": spoofed}
