# Lesson 5.1 Flashcards — Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| `/etc/passwd` vs `/etc/shadow` | `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only. | L1 Remember | `RHCSA` | Identity |
| UID 0 Meaning | User ID 0 always represents the Linux superuser (root) regardless of username string. | L2 Understand | `RHCSA` | Identity |
| `/sbin/nologin` Shell | Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. | L2 Understand | `RHCSA` | Identity |
| `visudo` Safety Benefit | Validates `/etc/sudoers` syntax before saving so a typo never breaks administrative `sudo` access. | L2 Understand | `RHCSA` | Privilege |
| `chage -M 90 -E ... user` | Configures password expiration policy (max age, warning days, lock date) for local Linux users. | L3 Apply | `RHCSA` | Passwords |
| `usermod -aG wheel alice` | Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups. | L3 Apply | `RHCSA` | Groups |
| `SIGTERM (15)` vs `SIGKILL (9)` | `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel. | L2 Understand | `RHCSA` | Processes |
| Job Control: `&`, `jobs`, `fg`, `bg`, `nohup` | `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout. | L2 Understand | `Shell-Bash` | Job Control |
