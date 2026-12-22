# Unit 06 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Validate `15 2 * * 1-5` vs `65 2 * * *`. Which passes `validate_cron_expression` and why?
- A. First passes; second fails because minute 65 > 59
- B. Both fail
- C. Second passes
- D. Both pass

**2.** `[L4]` An engineer moves `/home/dev/index.html` via `mv` to `/var/www/html` and Nginx returns 403 Forbidden. Root cause & fix?
- A. SELinux kept `user_home_t`; fix with `restorecon -Rv /var/www/html`
- B. Run `setenforce 0`
- C. chmod 777 /var/www
- D. Reboot

**3.** `[L4]` `firewall-cmd --add-port=8080/tcp` worked Friday, then vanished after Sunday reboot! Why?
- A. Omitted `--permanent` flag
- B. SELinux deleted port
- C. NTP drifted
- D. Swap ran out

**4.** `[L4]` Why must you run `touch /.autorelabel` before exiting `rd.break` after resetting root's password?
- A. Editing `/etc/shadow` drops its `shadow_t` SELinux context cleanly
- B. Clears journald
- C. Formats swap
- D. Updates GRUB

**5.** `[L4]` Nginx fails to bind TCP port `8443` under SELinux Enforcing even after `firewall-cmd --add-port=8443/tcp`. Next step?
- A. semanage port -a -t http_port_t -p tcp 8443
- B. Disable firewalld
- C. Uninstall Nginx
- D. chmod 777 /etc

**6.** `[L3]` In `detect_ntp_and_auth_anomalies`, rows show timestamps `100, 102, 99`. What defect triggers?
- A. ntp_skew_detected=True
- B. brute_force_ips
- C. Zero errors
- D. Disk failure

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
