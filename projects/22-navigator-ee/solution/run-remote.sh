#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
runtime=${1:-}
action=${2:-converge}
if [[ $runtime != native && $runtime != ee ]] || [[ $action != preflight && $action != converge ]]; then
    printf 'Usage · %s native|ee [preflight|converge]\n' "$0" >&2
    exit 2
fi

known_hosts=${EX294_KNOWN_HOSTS:-"$HOME/.ssh/known_hosts"}
release=${EX294_SITE_RELEASE:-atelier-v1}
if ! [[ -r $known_hosts && $release =~ ^[a-z0-9][a-z0-9-]{0,31}$ ]]; then
    printf '%s\n' 'Vérifiez le fichier known_hosts et la version de pratique.' >&2
    exit 2
fi
if ! [[ -S ${SSH_AUTH_SOCK:-} ]] || ! ssh-add -l >/dev/null; then
    printf '%s\n' 'Chargez la clé du laboratoire dans un agent SSH dédié.' >&2
    exit 2
fi

export ANSIBLE_CONFIG="$repo/ansible.cfg"
export ANSIBLE_HOST_KEY_CHECKING=True
inventory=inventories/lab/hosts.yml
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for target in web01 web02; do
    address=$(ansible-inventory -i "$repo/$inventory" --host "$target" | python3 -c '
import ipaddress
import json
import sys
print(ipaddress.IPv4Address(json.load(sys.stdin)["ansible_host"]))
')
    if ! ssh-keygen -F "$address" -f "$known_hosts" | grep -v '^#' >> "$work/known_hosts"; then
        printf 'Empreinte de %s absente du fichier approuvé.\n' "$target" >&2
        exit 2
    fi
done

chmod 0644 "$work/known_hosts"
deploy=projects/22-navigator-ee/solution/remote.yml
verify=projects/22-navigator-ee/tests/remote.yml
strict="-o StrictHostKeyChecking=yes -o BatchMode=yes -o GlobalKnownHostsFile=/dev/null"

if [[ $runtime == native ]]; then
    cd -- "$repo"
    export ANSIBLE_SSH_COMMON_ARGS="$strict -o UserKnownHostsFile=$work/known_hosts"
    ansible webservers -i "$inventory" --list-hosts
    ansible webservers -i "$inventory" -m ansible.builtin.ping
    if [[ $action == converge ]]; then
        bash scripts/check-convergence.sh --expect-hosts web01,web02 "$deploy" "$verify" \
            -i "$inventory" -e "p22_release=$release"
    fi
    exit
fi

engine=${EX294_OCI_ENGINE:-podman}
image=${EX294_EE_IMAGE:-localhost/ex294-ee:2.16.15}
# Runner ne doit pouvoir monter que le socket de cet agent, pas un répertoire
# contenant une clé ou un autre socket utilisateur.
shopt -s dotglob nullglob
agent_entries=("$(dirname -- "$SSH_AUTH_SOCK")"/*)
if (( ${#agent_entries[@]} != 1 )) || [[ ${agent_entries[0]} != "$SSH_AUTH_SOCK" ]]; then
    printf '%s\n' 'Placez le socket SSH_AUTH_SOCK seul dans le dossier temporaire de son agent.' >&2
    exit 2
fi

project="$work/project"
mkdir -p "$project"/{lab/tasks,scripts,inventories/lab/group_vars,inventories/lab/host_vars} \
    "$project/projects/22-navigator-ee"/{solution,tests}
mkdir -m 0700 "$work/home" "$work/launcher"
cp -- "$repo/ansible.cfg" "$project/"
for file in "$inventory" inventories/lab/group_vars/{managed,webservers}.yml inventories/lab/host_vars/web02.yml; do
    if [[ -L $repo/$file || ! -f $repo/$file ]]; then
        printf 'Fichier d’inventaire absent ou lien refusé · %s\n' "$file" >&2
        exit 2
    fi
    cp -- "$repo/$file" "$project/$file"
done
cp -- "$repo/lab/tasks/assert-managed.yml" "$project/lab/tasks/"
cp -- "$repo/scripts/"check_convergence.py "$repo/scripts/"check-convergence.sh "$project/scripts/"
cp -- "$repo/$deploy" "$project/$deploy"
cp -- "$repo/$verify" "$project/$verify"
cp -- "$repo/projects/22-navigator-ee/solution/verify-ee-access.sh" "$project/"
cp -- "$repo/projects/22-navigator-ee/solution/config/ansible-navigator.yml" "$work/navigator.yml"

mount=ro
container_opts=()
if [[ $engine == podman ]]; then
    # Le relabel s'applique seulement aux copies temporaires montées.
    mount=ro,Z
    container_opts+=(--co=--userns=keep-id)
fi
# Runner monte automatiquement le répertoire courant en écriture. Ce
# répertoire vide est distinct des sources montées dans /workspace.
cd -- "$work/launcher"
export ANSIBLE_NAVIGATOR_CONFIG="$work/navigator.yml"
nav=(ansible-navigator exec -m stdout --ce "$engine" --eei "$image" --pp never
     --log-file "$work/navigator.log"
     --eev "$project:/workspace:$mount" "$work/known_hosts:/run/ex294-known_hosts:$mount"
     --senv ANSIBLE_CONFIG=/workspace/ansible.cfg ANSIBLE_HOST_KEY_CHECKING=True
     "ANSIBLE_SSH_COMMON_ARGS=$strict -o UserKnownHostsFile=/run/ex294-known_hosts")
nav+=("${container_opts[@]}")
ee_exec() {
    bash "$repo/projects/22-navigator-ee/solution/assert-ee-image.sh"
    HOME="$work/home" "${nav[@]}" -- "$@"
}
ee_exec bash /workspace/verify-ee-access.sh
ee_exec ansible webservers -i "/workspace/$inventory" --list-hosts
ee_exec ansible webservers -i "/workspace/$inventory" -m ansible.builtin.ping
if [[ $action == converge ]]; then
    ee_exec bash /workspace/scripts/check-convergence.sh --expect-hosts web01,web02 \
        "/workspace/$deploy" "/workspace/$verify" -i "/workspace/$inventory" -e "p22_release=$release"
fi
