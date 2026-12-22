# Lesson 13.2 Flashcards — IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Kerberos Architecture (KDC, TGT, TGS) | Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys. | L2 Understand | `CompTIA-Sec+` | IAM |
| SAML 2.0 vs OAuth 2.0 vs OIDC | SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0). | L2 Understand | `CompTIA-Sec+` | Federation |
| MFA Factor Categories | Knowledge (password/PIN), Possession (FIDO2 key/smartcard), Inherence (biometrics), plus Location/Context. | L1 Remember | `CompTIA-Sec+` | Authentication |
| FIDO2 / WebAuthn Phishing Resistance | Origin-bound asymmetric cryptographic challenge stops fake lookalike login sites from relaying credentials cleanly. | L3 Apply | `CompTIA-Sec+` | Authentication |
| Zero Trust Core Architecture | Never trust implicitly, always verify explicitly: Control Plane (PDP/Policy Engine) + Data Plane (PEP enforcing per-request). | L2 Understand | `CompTIA-Sec+` | Zero Trust |
| Least Privilege vs Separation of Duties | Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud. | L2 Understand | `CompTIA-Sec+` | Access Control |
| RBAC vs ABAC vs MAC | RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels. | L2 Understand | `CompTIA-Sec+` | Access Control |
| Physical Controls: Mantrap & Bollards | Access-control vestibule traps tailgaters between interlocked doors; steel bollards block vehicle ramming. | L1 Remember | `CompTIA-Sec+` | Physical |
