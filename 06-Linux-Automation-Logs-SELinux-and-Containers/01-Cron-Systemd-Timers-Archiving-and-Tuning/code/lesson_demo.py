"""Lesson 6.1 Runnable Python Demo — Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`."""

print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
