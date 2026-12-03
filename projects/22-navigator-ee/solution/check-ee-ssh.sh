#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == --help ]]; then
    printf '%s\n' 'Usage · check-ee-ssh.sh IMAGE_SSHD_LOCALE (Docker, OpenSSH serveur et utilisateur ex294).'
    exit
fi
fixture=${1:?Indiquez l’image locale du serveur SSH synthétique.}
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
export EX294_OCI_ENGINE=docker
image=${EX294_EE_IMAGE:-localhost/ex294-ee:2.16.15}
bash "$repo/projects/22-navigator-ee/solution/assert-ee-image.sh"
docker image inspect "$fixture" >/dev/null
work=$(mktemp -d)
server=
unset SSH_AGENT_PID SSH_AUTH_SOCK
cleanup() {
    if [[ -n ${server:-} ]]; then docker rm -f "$server" >/dev/null; fi
    if [[ -n ${SSH_AGENT_PID:-} ]]; then ssh-agent -k >/dev/null; fi
    rm -rf -- "$work"
}
trap cleanup EXIT
mkdir -m 0700 "$work"/{home,server,agent,launcher}
for key in client host incorrect; do ssh-keygen -q -t ed25519 -N '' -f "$work/$key"; done
install -m 0600 "$work/host" "$work/server/host"
install -m 0644 "$work/client.pub" "$work/server/authorized_keys"
printf '[127.0.0.1]:2222 %s\n' "$(cut -d ' ' -f 1,2 "$work/host.pub")" > "$work/known"
printf '[127.0.0.1]:2222 %s\n' "$(cut -d ' ' -f 1,2 "$work/incorrect.pub")" > "$work/wrong"
eval "$(ssh-agent -s -a "$work/agent/socket")" >/dev/null
ssh-add "$work/client"
cat > "$work/server/sshd_config" <<'EOF'
Port 2222
ListenAddress 127.0.0.1
HostKey /fixture/host
AuthorizedKeysFile /fixture/authorized_keys
StrictModes no
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
AllowUsers ex294
EOF
# StrictModes concerne la fixture bind-mount lue en lecture seule. La clé
# d'hôte et l'authentification publique du client sont vérifiées par OpenSSH.
server=$(docker run -d --pull=never --network none --user root \
    --mount "type=bind,src=$work/server,dst=/fixture,readonly" "$fixture" \
    bash -ec 'usermod -p "*" ex294; exec /usr/sbin/sshd -D -e -f /fixture/sshd_config')
for _ in {1..20}; do
    if docker logs "$server" 2>&1 | grep -F 'Server listening on 127.0.0.1 port 2222'; then break; fi
    sleep 0.2
done
docker logs "$server" 2>&1 | grep -F 'Server listening on 127.0.0.1 port 2222'

cd -- "$work/launcher"
export HOME="$work/home" ANSIBLE_NAVIGATOR_CONFIG="$repo/projects/22-navigator-ee/solution/config/ansible-navigator.yml"
try_ssh() {
    local known=$1
    bash "$repo/projects/22-navigator-ee/solution/assert-ee-image.sh" || return
    ansible-navigator exec -m stdout --ce docker --eei "$image" --pp never --osc4 false \
        --co="--network=container:$server" --log-file "$work/navigator.log" \
        --eev "$known:/run/ex294-known_hosts:ro" \
        -- ssh -p 2222 -o ConnectTimeout=3 -o BatchMode=yes -o StrictHostKeyChecking=yes \
        -o GlobalKnownHostsFile=/dev/null -o UserKnownHostsFile=/run/ex294-known_hosts ex294@127.0.0.1 id -un
}
try_ssh "$work/known" > "$work/accepted.log" 2>&1 || { cat "$work/accepted.log"; exit 1; }
grep -Fx ex294 "$work/accepted.log"
if try_ssh "$work/wrong" > "$work/rejected.log" 2>&1 ||
    ! grep -F 'Host key verification failed' "$work/rejected.log"; then
    cat "$work/rejected.log" >&2
    exit 1
fi
if (unset SSH_AUTH_SOCK; try_ssh "$work/known") > "$work/agent.log" 2>&1 ||
    ! grep -F 'Permission denied (publickey' "$work/agent.log"; then
    cat "$work/agent.log" >&2
    exit 1
fi
printf '%s\n' 'OK · agent accepté, mauvaise clé d’hôte refusée, absence d’agent refusée'
