# Unit 13 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L4]` Inspect `hash_and_verify_password`: why does the solution enforce `len(salt) >= 16` and `hmac.compare_digest`?
- A. Short salts permit precomputation; `==` leaks prefix match timing
- B. Raises AES speed
- C. Compresses UTF-8
- D. Bypasses 100k loops

**2.** `[L3]` `evaluate_zero_trust_access` sees valid user + MFA, yet `device_compliant=False`. Outcome?
- A. allow=True
- B. allow=False, reasons=['UNTRUSTED_DEVICE']
- C. MFA_REQUIRED
- D. RBAC_DENIED

**3.** `[L3]` Check `verify_x509_chain_record`: Leaf claims `issuer='IntCA'`, yet next cert is `subject='OtherCA'`. Result?
- A. valid=True
- B. valid=False with `BROKEN_LINK:web.corp`
- C. EXPIRED only
- D. REVOKED

**4.** `[L3]` Two users share identical password `'Summer2026!'` under salted PBKDF2. How do stored hashes compare?
- A. Identical hex strings
- B. Completely different digests because unique per-user salts randomize inputs
- C. Shorter strings
- D. Reversed order

**5.** `[L4]` Why does checking `revoked` flags (`CRL`/`OCSP`) matter even when `not_before <= now <= not_after` passes cleanly?
- A. Stolen private keys stay inside expiry dates until CA revokes them!
- B. Expiration auto-deletes files
- C. Valid dates ignore CAs
- D. Revocation extends expiry

**6.** `[L4]` Compare encrypting 10 TB backups with pure `RSA-2048` directly vs hybrid `AES-256-GCM` wrapped with `RSA-2048`.
- A. RSA can't encrypt large files cleanly; hybrid wraps fast AES keys!
- B. RSA compresses backups
- C. AES has no key
- D. Identical runtime

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
