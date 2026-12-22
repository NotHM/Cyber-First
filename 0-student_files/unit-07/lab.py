"""Unit 07 Student Lab — OSI Encapsulation, MAC/CAM Switch Table & ARP Spoof Check."""


def map_osi_layer(layer_num: int) -> dict[str, str]:
    """Return layer name, PDU (Bits, Frame, Packet, Segment, Data), and TCP/IP equivalent for OSI 1..7."""
    raise NotImplementedError("TODO: Implement OSI 7-layer decoder.")


def simulate_cam_switch(events: list[tuple[str, str, str]]) -> dict[str, object]:
    """Simulate Ethernet CAM learning & forwarding for tuples (in_port, src_mac, dst_mac)."""
    raise NotImplementedError("TODO: Implement Layer 2 MAC learning & unknown-unicast flooding.")


def detect_arp_spoofing(arp_table: list[tuple[str, str]]) -> list[str]:
    """Given (ip, mac) ARP bindings, return sorted IPs mapped to multiple conflicting MAC addresses."""
    raise NotImplementedError("TODO: Implement ARP spoofing conflict detector.")
