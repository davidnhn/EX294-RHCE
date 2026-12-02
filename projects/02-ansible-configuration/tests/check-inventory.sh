#!/usr/bin/env bash
set -euo pipefail

yaml_inventory=${1:-inventories/lab/hosts.yml}
ini_inventory=${2:-inventories/lab/hosts.ini}
work=$(mktemp -d)
trap 'rm -f -- "$work/yaml.json" "$work/ini.json"; rmdir -- "$work"' EXIT

ansible-inventory -i "$yaml_inventory" --list > "$work/yaml.json"
ansible-inventory -i "$ini_inventory" --list > "$work/ini.json"
python - "$work/yaml.json" "$work/ini.json" <<'PY'
import json
import sys
from pathlib import Path

yaml, ini = [json.loads(Path(path).read_text()) for path in sys.argv[1:]]
for inventory in (yaml, ini):
    assert set(inventory["managed"]["children"]) == {"webservers", "infrastructure"}, "Hiérarchie managed"
    assert set(inventory["webservers"]["hosts"]) == {"web01", "web02"}, "Membres webservers"
    assert set(inventory["infrastructure"]["hosts"]) == {"infra01"}, "Membres infrastructure"
    hosts = inventory["_meta"]["hostvars"]
    assert set(hosts) == {"web01", "web02", "infra01"}, "Nœuds administrés"
    assert len({host["ansible_host"] for host in hosts.values()}) == 3, "Adresses distinctes"
    assert all(host["ansible_user"] == "automation" for host in hosts.values()), "Utilisateur de groupe"
    assert hosts["web01"]["web_team"] == "operations", "Équipe de groupe"
    assert hosts["web02"]["web_team"] == "platform", "Exception d'hôte"
for group in ("managed", "webservers", "infrastructure"):
    for relation in ("hosts", "children"):
        assert sorted(yaml[group].get(relation, [])) == sorted(ini[group].get(relation, [])), group
assert yaml["_meta"]["hostvars"] == ini["_meta"]["hostvars"], "Variables différentes"
print("OK · groupes et variables INI/YAML")
PY

selection=$(ansible -i "$yaml_inventory" 'managed:&webservers:!web02' --list-hosts)
[[ $selection == *'hosts (1):'* && $selection == *'web01'* ]]
printf 'OK · intersection et exclusion\n'
