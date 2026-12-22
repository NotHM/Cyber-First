"""Lesson 16.5 Runnable Python Demo — Applied Cases (case1–case4) & 2-Year Cyber-First Capstone Demo Day."""

print("[Unit 16 Worked Demo] Quantitative Risk SLE / ALE")
av, ef, aro = 100000.0, 0.40, 0.50
sle = av * ef
ale = sle * aro
print(f"SLE=${sle:,.2f} -> ALE=${ale:,.2f}/yr")
