# Unit 05 Interactive Active-Recall Coach

Prompt 1: Think carefully about /etc/passwd vs /etc/shadow. Take four seconds to state your answer aloud. [PAUSE 4s] Check: /etc/passwd holds public user metadata (7 colon fields); /etc/shadow locks salted password hashes for root only. [PAUSE 2s]

Prompt 2: Think carefully about UID 0 Meaning. Take four seconds to state your answer aloud. [PAUSE 4s] Check: User ID 0 always represents the Linux superuser (root) regardless of username string. [PAUSE 2s]

Prompt 3: Think carefully about /sbin/nologin Shell. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. [PAUSE 2s]

Prompt 4: Think carefully about visudo Safety Benefit. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Validates /etc/sudoers syntax before saving so a typo never breaks administrative sudo access. [PAUSE 2s]

Prompt 5: Think carefully about chage -M 90 -E ... user. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Configures password expiration policy (max age, warning days, lock date) for local Linux users. [PAUSE 2s]

Prompt 6: Think carefully about usermod -aG wheel alice. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Appends (-a) user alice to supplementary group wheel WITHOUT removing existing groups. [PAUSE 2s]

Prompt 7: Think carefully about SIGTERM (15) vs SIGKILL (9). Take four seconds to state your answer aloud. [PAUSE 4s] Check: kill -15 requests graceful cleanup/flush before exit; kill -9 terminates immediately via kernel. [PAUSE 2s]

Prompt 8: Think carefully about Job Control: &, jobs, fg, bg, nohup. Take four seconds to state your answer aloud. [PAUSE 4s] Check: & starts background job; jobs lists; fg/bg resume; nohup/disown detach from SIGHUP on logout. [PAUSE 2s]
