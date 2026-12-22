"""Unit 07 Reference Solution — OSI Encapsulation, MAC/CAM Switch Table & ARP Spoof Check."""

from collections import defaultdict


def map_osi_layer(layer_num: int) -> dict[str, str]:
    osi = {
        1: {"name": "Physical", "pdu": "Bits", "tcpip": "Network Access"},
        2: {"name": "Data Link", "pdu": "Frame", "tcpip": "Network Access"},
        3: {"name": "Network", "pdu": "Packet", "tcpip": "Internet"},
        4: {"name": "Transport", "pdu": "Segment", "tcpip": "Transport"},
        5: {"name": "Session", "pdu": "Data", "tcpip": "Application"},
        6: {"name": "Presentation", "pdu": "Data", "tcpip": "Application"},
        7: {"name": "Application", "pdu": "Data", "tcpip": "Application"},
    }
    if layer_num not in osi:
        raise ValueError(f"OSI layer must be 1..7, got {layer_num}")
    return osi[layer_num]


def simulate_cam_switch(events: list[tuple[str, str, str]]) -> dict[str, object]:
    cam: dict[str, str] = {}
    actions: list[str] = []
    for in_port, src_mac, dst_mac in events:
        cam[src_mac.upper()] = in_port
        dst = dst_mac.upper()
        if dst == "FF:FF:FF:FF:FF:FF" or dst not in cam:
            actions.append(f"FLOOD_EXCEPT:{in_port}")
        elif cam[dst] == in_port:
            actions.append(f"DROP_SAME_PORT:{in_port}")
        else:
            actions.append(f"FORWARD:{cam[dst]}")
    return {"cam_table": cam, "actions": actions}


def detect_arp_spoofing(arp_table: list[tuple[str, str]]) -> list[str]:
    seen: dict[str, set[str]] = defaultdict(set)
    for ip, mac in arp_table:
        seen[ip].add(mac.upper())
    return sorted(ip for ip, macs in seen.items() if len(macs) > 1)
