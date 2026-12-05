#!/usr/bin/env bash
# Contrôles de provenance et de configuration reproductibles depuis le clone.
set -euo pipefail

if [[ $# != 2 ]]; then
    printf 'Usage · bash check-controller.sh BARE SHA_INITIAL\n' >&2
    exit 2
fi
root=$(git rev-parse --show-toplevel)
[[ $(pwd -P) == "$(cd -- "$root" && pwd -P)" ]]
[[ $(git branch --show-current) == atelier/aurore ]]
[[ $(realpath -- "$(git remote get-url origin)") == "$(realpath -- "$1")" ]]
[[ $(git rev-parse refs/remotes/origin/main) == "$2" ]]
git merge-base --is-ancestor "$2" HEAD
[[ $(git ls-remote origin refs/heads/atelier/aurore | cut -f1) == "$(git rev-parse HEAD)" ]]
env -u ANSIBLE_CONFIG ansible --version | grep -Fx "  config file = $root/ansible.cfg"
env -u ANSIBLE_CONFIG ansible-config dump --format json | python3 -c '
import json, sys
config = {item["name"]: item for item in json.load(sys.stdin)}
assert config["HOST_KEY_CHECKING"]["value"] is True
assert config["DEFAULT_HOST_LIST"]["value"] == [sys.argv[1] + "/inventories/aurore.yml"]
assert config["COLLECTIONS_PATHS"]["value"] == [sys.argv[1] + "/collections"]
' "$root"
env -u ANSIBLE_CONFIG ansible-inventory --list | python3 -c '
import json, sys
inventory = json.load(sys.stdin)
assert set(inventory["managed"]["children"]) == {"webservers", "infrastructure"}
assert set(inventory["webservers"]["hosts"]) == {"web01", "web02"}
assert inventory["infrastructure"]["hosts"] == ["infra01"]
assert set(inventory["_meta"]["hostvars"]) == {"web01", "web02", "infra01"}
'
printf 'OK · origine, branche, commit publié, configuration et groupes Aurore\n'
