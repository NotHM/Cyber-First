"""Unit 10 Student Lab — Port Security, DHCP Snooping, DAI & Wireless WPA3 Audit."""


def audit_switch_port_hardening(ports: list[dict]) -> dict[str, list[str]]:
    """Flag access ports missing port-security, DHCP snooping untrusted boundary, or BPDU guard."""
    raise NotImplementedError("TODO: Implement Layer 2 switch security auditor.")


def detect_wireless_threats(beacons: list[dict], expected_ssid: str, trusted_bssid_ouis: list[str]) -> list[str]:
    """Detect Evil Twin / Rogue APs (matching SSID with untrusted BSSID or downgraded WEP/OPEN/WPS)."""
    raise NotImplementedError("TODO: Implement WLAN Evil Twin & weak encryption detector.")


def select_hsrp_active_router(routers: list[dict]) -> str:
    """Elect HSRP active gateway by highest priority, tie-break highest IPv4 address."""
    raise NotImplementedError("TODO: Implement HSRP active router election.")
