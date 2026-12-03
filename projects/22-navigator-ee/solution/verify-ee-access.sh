#!/usr/bin/env bash
set -euo pipefail

test -r /workspace/ansible.cfg
test -r /run/ex294-known_hosts
awk '$5 == "/workspace" && $6 ~ /(^|,)ro(,|$)/ { workspace = $3 " " $4 }
     $5 == "/run/ex294-known_hosts" && $6 ~ /(^|,)ro(,|$)/ { known_hosts = 1 }
     $6 ~ /(^|,)rw(,|$)/ { writable[$3 " " $4] = 1 }
     END { exit !(workspace && known_hosts && !writable[workspace]) }' /proc/self/mountinfo
test -S "$SSH_AUTH_SOCK"
ssh-add -l >/dev/null
ansible-config dump --only-changed | grep -F 'HOST_KEY_CHECKING(env: ANSIBLE_HOST_KEY_CHECKING) = True'
