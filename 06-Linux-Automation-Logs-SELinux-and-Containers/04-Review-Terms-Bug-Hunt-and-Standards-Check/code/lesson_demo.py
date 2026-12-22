"""Lesson 6.4 Runnable Python Demo — Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check."""

print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
