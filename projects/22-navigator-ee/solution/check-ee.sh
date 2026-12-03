#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
engine=${EX294_OCI_ENGINE:-podman}
image=${EX294_EE_IMAGE:-localhost/ex294-ee:2.16.15}
work=$(mktemp -d)
unset SSH_AGENT_PID SSH_AUTH_SOCK
cleanup() {
    if [[ -n ${SSH_AGENT_PID:-} ]]; then ssh-agent -k >/dev/null; fi
    rm -rf -- "$work"
}
trap cleanup EXIT

mkdir -m 0700 "$work/home" "$work/agent" "$work/project" "$work/launcher"
project="$work/project"
cp -- "$repo/ansible.cfg" "$project/"
cp -- "$repo/projects/22-navigator-ee/solution/site.yml" "$project/probe.yml"
cp -- "$repo/projects/22-navigator-ee/tests/verify.yml" "$project/verify.yml"
cp -- "$repo/projects/22-navigator-ee/solution/verify-ee-access.sh" "$project/"
cp -- "$repo/projects/22-navigator-ee/solution/config/ansible-navigator.yml" "$work/navigator.yml"
cat > "$project/probe-access.sh" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" != 0
test -r /workspace/probe.yml
test ! -e /root/.ssh/test-key
test ! -e /home/ex294/.ssh/test-key
test ! -w /workspace/probe.yml
test ! -d /workspace/.git
ssh-keygen -F 192.0.2.22 -f /run/ex294-known_hosts >/dev/null
bash /workspace/verify-ee-access.sh
python --version
ansible --version
EOF

# La clé privée synthétique demeure hors de tous les chemins montés.
ssh-keygen -q -t ed25519 -N '' -f "$work/test-key"
eval "$(ssh-agent -s -a "$work/agent/socket")" >/dev/null
ssh-add "$work/test-key" >/dev/null
printf '192.0.2.22 %s\n' "$(cut -d ' ' -f 1,2 "$work/test-key.pub")" > "$work/known_hosts"

export ANSIBLE_NAVIGATOR_CONFIG="$work/navigator.yml" ANSIBLE_NOCOLOR=1
export ANSIBLE_CONFIG="$project/ansible.cfg" ANSIBLE_HOST_KEY_CHECKING=True
cd -- "$work/launcher"
mount=ro
container_opts=()
if [[ $engine == podman ]]; then
    mount=ro,Z
    container_opts+=(--co=--userns=keep-id)
fi
nav=(-m stdout --ce "$engine" --ee true --eei "$image" --pp never
     --log-file "$work/navigator.log" --eev "$project:/workspace:$mount" "$work/known_hosts:/run/ex294-known_hosts:$mount"
     --senv ANSIBLE_CONFIG=/workspace/ansible.cfg ANSIBLE_HOST_KEY_CHECKING=True)
nav+=("${container_opts[@]}" --osc4 false)
container_nav() {
    local action=$1
    shift
    bash "$repo/projects/22-navigator-ee/solution/assert-ee-image.sh" || return
    # Les deux playbooks de test utilisent une copie jetable. Runner monte
    # leurs fichiers et le répertoire de résultats selon le mode « run ».
    HOME="$work/home" ansible-navigator "$action" "${nav[@]}" "$@"
}

if container_nav images > "$work/images.yml" 2>&1; then
    grep -F "$image" "$work/images.yml"
elif [[ $engine == docker ]] && grep -Fq "KeyError: 'tag'" "$work/images.yml"; then
    # Navigator 25.5.0 attend un champ tag dans la liste Docker.
    printf '%s\n' 'Navigator images · format Docker incompatible, contrôle direct via image inspect.'
    "$engine" image inspect --format '{{.Id}} {{.Config.User}}' "$image"
else
    cat "$work/images.yml" >&2
    exit 1
fi
container_nav exec -- bash /workspace/probe-access.sh
(cd -- "$project"; container_nav run probe.yml -i localhost, --pae true --pas "$work/ee.json")
(cd -- "$project"; container_nav run verify.yml -i localhost, --pae false)
container_nav doc community.general.ini_file > "$work/ee-doc.log"
grep -F 'community.general.ini_file' "$work/ee-doc.log"

if container_nav exec --eei localhost/ex294-image-absente:diagnostic -- true > "$work/missing-image.log" 2>&1; then
    printf '%s\n' 'Une image volontairement absente a été acceptée.' >&2
    exit 1
fi
if ! grep -F 'Pull policy is set to' "$work/missing-image.log" ||
    ! grep -F 'found locally' "$work/missing-image.log"; then
    cat "$work/missing-image.log" >&2
    exit 1
fi
container_nav exec --senv ANSIBLE_COLLECTIONS_PATH=/missing -- ansible-doc community.general.ini_file \
    > "$work/missing-collection.log" 2>&1
if ! grep -F 'community.general.ini_file was not found' "$work/missing-collection.log"; then
    cat "$work/missing-collection.log" >&2
    exit 1
fi
if container_nav exec -- test -r /workspace/fichier-absent; then
    printf '%s\n' 'Le chemin de diagnostic devrait être absent.' >&2
    exit 1
fi

printf '%s\n' 'OK · utilisateur, montages, agent SSH synthétique, inventaire de l’EE et diagnostics'
