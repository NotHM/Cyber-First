"""Lesson 6.3 Runnable Python Demo — SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers."""

print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
