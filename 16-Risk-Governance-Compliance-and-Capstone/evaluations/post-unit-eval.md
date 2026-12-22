# Unit 16 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Calculate `compute_quantitative_risk(asset_value=100000, exposure_factor=0.40, aro=0.50, control_annual_cost=12000)`.
- A. SLE=40000, ALE=20000, MITIGATE (+8000 net savings)
- B. SLE=20000, ALE=40000, ACCEPT
- C. SLE=12000, ALE=6000, ACCEPT
- D. Raises ValueError

**2.** `[L4]` What does `compute_quantitative_risk(50000, 0.20, 0.25, 8000)` recommend (`SLE=10000, ALE=2500` vs `$8,000` control)?
- A. MITIGATE
- B. ACCEPT_OR_TRANSFER (`$2,500 ALE` < `$8,000` annual control cost!)
- C. Avoid business
- D. ValueError

**3.** `[L3]` Hospital student clinic processes cards (`cardholder`), PHI & student grades. Compliance map?
- A. ['FERPA', 'HIPAA', 'PCI-DSS']
- B. ['GDPR', 'SOX']
- C. ['PCI-DSS'] only
- D. Empty list

**4.** `[L3]` Run `score_nist_csf_maturity({'Govern':4,'Identify':3,'Protect':4,'Detect':3,'Respond':3,'Recover':2})`.
- A. compliant=True
- B. compliant=False, gaps=['Recover']
- C. gaps=['Govern']
- D. ValueError

**5.** `[L3]` In `lab.sh`, what does `generate_exec_summary` output for 4 `PASS` lines and 1 `FAIL` line?
- A. `PASS=4 FAIL=1`
- B. Only failures
- C. Boolean True
- D. SyntaxError

**6.** `[L4]` Startup outsources all credit cards to Stripe iframes avoiding server storage. Risk strategy?
- A. Transference / Scope Avoidance (removes servers from PCI CDE audit scope)
- B. Risk Acceptance
- C. Blind Ignorance
- D. Double Encryption

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
