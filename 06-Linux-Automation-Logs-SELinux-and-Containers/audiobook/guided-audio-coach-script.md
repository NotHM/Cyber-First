# Unit 06 Interactive Active-Recall Coach

Prompt 1: Think carefully about SELinux Enforcing vs Permissive vs Disabled. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. [PAUSE 2s]

Prompt 2: Think carefully about restorecon -Rv /var/www/html. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Relabels files recursively to match official SELinux policy contexts (fixes mv context carryover!). [PAUSE 2s]

Prompt 3: Think carefully about Why mv Breaks SELinux While cp Works. Take four seconds to state your answer aloud. [PAUSE 4s] Check: mv preserves source label (e.g. user_home_t); cp inherits destination parent folder's default label (httpd_sys_content_t). [PAUSE 2s]

Prompt 4: Think carefully about setsebool -P httpd_can_network_connect on. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Toggles runtime SELinux boolean persistently (-P) without disabling Enforcing policy. [PAUSE 2s]

Prompt 5: Think carefully about semanage port -a -t http_port_t -p tcp 8443. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Permits httpd_t processes to bind custom TCP port 8443 under SELinux port labeling. [PAUSE 2s]

Prompt 6: Think carefully about firewall-cmd --permanent --add-service=https. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Writes rule to persistent firewalld zone config; requires --reload to take effect. [PAUSE 2s]

Prompt 7: Think carefully about Persistent journald Path. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Creating /var/log/journal with Storage=auto preserves systemd logs across server reboots. [PAUSE 2s]

Prompt 8: Think carefully about chronyd / chronyc tracking. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. [PAUSE 2s]
