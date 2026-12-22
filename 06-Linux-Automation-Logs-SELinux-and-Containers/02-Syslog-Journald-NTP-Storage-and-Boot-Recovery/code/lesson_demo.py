"""Lesson 6.2 Runnable Python Demo — Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair."""

print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
