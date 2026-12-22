"""Unit 12 Paper-to-Code Verification Check."""

P1_WILDCARD_SLASH26 = ""   # TODO: Cisco ACL wildcard mask for /26 (255.255.255.192)
P2_ACL_MATCH_ORDER = ""    # TODO: Evaluation order in router ACLs ('first-match' or 'best-match')
P3_IPSEC_ENCRYPT_PROTO = ""  # TODO: IPsec protocol providing payload encryption ('AH' or 'ESP')


def invert_subnet_mask_octet(mask_octet: int) -> int:
    """Return Cisco wildcard octet = 255 - mask_octet."""
    raise NotImplementedError("TODO: Implement wildcard octet inversion.")
