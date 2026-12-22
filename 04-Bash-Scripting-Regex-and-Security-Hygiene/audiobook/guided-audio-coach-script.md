# Unit 04 Interactive Active-Recall Coach

Prompt 1: Think carefully about #!/usr/bin/env bash Advantage. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Looks up bash on PATH environment variable portably across Linux (/bin/bash) and macOS/BSD (/usr/local/bin/bash). [PAUSE 2s]

Prompt 2: Think carefully about set -e (errexit). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Aborts script immediately if an unguarded command returns a non-zero exit status. [PAUSE 2s]

Prompt 3: Think carefully about set -u (nounset). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Treats expanding an unset variable as an error instead of silently substituting empty string. [PAUSE 2s]

Prompt 4: Think carefully about set -o pipefail. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Makes a pipeline fail if ANY stage fails, not just the rightmost command. [PAUSE 2s]

Prompt 5: Think carefully about quoted dollar at vs quoted dollar star. Take four seconds to state your answer aloud. [PAUSE 4s] Check: quoted dollar at expands each positional argument separately preserving spaces; quoted dollar star joins into one string. [PAUSE 2s]

Prompt 6: Think carefully about dollar hash argument count, dollar zero script name, dollar question-mark exit code, double-dollar process ID. Take four seconds to state your answer aloud. [PAUSE 4s] Check: dollar hash argument count arg count, dollar zero script name script name, dollar question-mark exit code last exit code, double-dollar process ID current shell PID. [PAUSE 2s]

Prompt 7: Think carefully about trap 'rm -rf "$TMP"' EXIT. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Registers guaranteed cleanup code running when a script exits normally or via error/signal. [PAUSE 2s]

Prompt 8: Think carefully about bash -n script.sh vs bash -x. Take four seconds to state your answer aloud. [PAUSE 4s] Check: -n validates syntax without running commands; -x prints trace of expanded commands live. [PAUSE 2s]
