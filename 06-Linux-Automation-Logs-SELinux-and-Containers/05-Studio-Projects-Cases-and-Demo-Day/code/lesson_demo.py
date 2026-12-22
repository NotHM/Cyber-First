"""Lesson 6.5 Runnable Python Demo — Applied Cases (case1–case4) & RHCSA Remediation Demo Day."""

print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
