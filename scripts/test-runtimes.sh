#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export ANSIBLE_CONFIG="$PWD/ansible.cfg" ANSIBLE_NAVIGATOR_CONFIG="$PWD/ansible-navigator.yml"
export ANSIBLE_HOST_KEY_CHECKING=True ANSIBLE_NOCOLOR=1
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

p22=projects/22-navigator-ee
nav=(ansible-navigator -m stdout --ee false --osc4 false --log-file "$work/navigator.log")
"${nav[@]}" --version | grep -Fx 'ansible-navigator 25.5.0'
"${nav[@]}" settings --effective > "$work/settings.yml"
python3 - "$work/settings.yml" <<'PY'
import sys
import yaml

with open(sys.argv[1]) as source:
    config = yaml.safe_load(source)["ansible-navigator"]
assert config["mode"] == "stdout"
assert config["execution-environment"]["enabled"] is False
PY
"${nav[@]}" config dump --only-changed > "$work/config.log"
grep -F 'HOST_KEY_CHECKING(env: ANSIBLE_HOST_KEY_CHECKING) = True' "$work/config.log"
"${nav[@]}" inventory -i inventories/lab/hosts.yml --graph > "$work/inventory.log"
for host in web01 web02 infra01; do grep -F "$host" "$work/inventory.log"; done
"${nav[@]}" doc community.general.ini_file > "$work/doc.log"
grep -F 'community.general.ini_file' "$work/doc.log"
"${nav[@]}" collections > "$work/collections.yml"
grep -F 'name: community.general' "$work/collections.yml"

"${nav[@]}" run "$p22/solution/site.yml" -i localhost, --pae true --pas "$work/result.json"
"${nav[@]}" run "$p22/tests/verify.yml" -i localhost, --pae false
"${nav[@]}" replay "$work/result.json" > "$work/replay.log"
grep -F 'Core 2.16.15' "$work/replay.log"
python3 - "$work/result.json" <<'PY'
import json
import sys

with open(sys.argv[1]) as source:
    run = json.load(source)
task = run["plays"][0]["tasks"][-1]
assert task["__host"] == "localhost"
assert task["__changed"] is False
assert task["res"]["msg"].startswith("Core 2.16.15 via ")
PY

# Le mauvais inventaire peut donner une commande réussie et zéro cible.
"${nav[@]}" run "$p22/solution/remote.yml" -i localhost, --pae false --list-hosts > "$work/wrong-inventory.log" 2>&1
grep -F 'hosts (0)' "$work/wrong-inventory.log"

printf '%s\n' 'ansible-navigator:' '  mode: inconnu' > "$work/bad.yml"
if (cd -- "$work"; ANSIBLE_NAVIGATOR_CONFIG="$work/bad.yml" ansible-navigator settings --effective) \
    > "$work/bad-settings.log" 2>&1 ||
    ! grep -Fq 'inconnu' "$work/bad-settings.log"; then
    cat "$work/bad-settings.log" >&2
    exit 1
fi

touch "$work/known_hosts"
if env -u SSH_AUTH_SOCK EX294_KNOWN_HOSTS="$work/known_hosts" bash "$p22/solution/run-remote.sh" ee preflight \
    > "$work/no-agent.log" 2>&1 || ! grep -Fq 'agent SSH dédié' "$work/no-agent.log"; then
    cat "$work/no-agent.log" >&2
    exit 1
fi

python3 - <<'PY'
import json
from pathlib import Path

config = json.loads(Path(".devcontainer/devcontainer.json").read_text())
assert config["remoteUser"] == "ex294"
assert "target=/workspace" in config["workspaceMount"]
assert config["containerEnv"]["ANSIBLE_CONFIG"] == "/workspace/ansible.cfg"
assert config["containerEnv"]["ANSIBLE_HOST_KEY_CHECKING"] == "True"
assert not config.get("privileged", False)
assert "docker.sock" not in repr(config)
PY

bash projects/23-git-vscode/solution/git-lab.sh
printf '%s\n' 'OK · Navigator natif, artefact et diagnostics de runtime'
