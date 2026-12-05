#!/usr/bin/env bash
# Les seules exécutions Ansible interactives sont des rendus locaux.
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
subtree=projects/24-enterprise-infrastructure/solution/enterprise
work=$(mktemp -d /tmp/ex294-entreprise.XXXXXXXX)
trap 'rm -rf -- "$work"' EXIT
workspace="$work/espace entreprise"
mkdir -- "$workspace" "$work/out" "$work/resources"

# La copie de CI vient de la révision testée. L’option --worktree sert au test avant commit.
if [[ ${1-} == --worktree ]]; then
    tar -C "$repo/$subtree" --exclude=.local --exclude=.lab --exclude=__pycache__ -cf - . |
        tar -xf - -C "$workspace"
else
    git -C "$repo" archive "HEAD:$subtree" | tar -xf - -C "$workspace"
fi
cd -- "$workspace"
unset ANSIBLE_CONFIG ANSIBLE_NAVIGATOR_CONFIG ANSIBLE_COLLECTIONS_PATH ANSIBLE_ROLES_PATH
export ANSIBLE_NOCOLOR=1

# En CI et avec le bundle du lot 5, installer les artefacts versionnés sans Galaxy réseau.
# Un lancement statique sans bundle réutilise les collections déjà installées.
if [[ -n ${EX294_TEST_COLLECTIONS:-} ]]; then
    role_archive=${EX294_TEST_ROLE_ARCHIVE:-"$work/resources/ex294_local_notice.tar.gz"}
    if [[ -z ${EX294_TEST_ROLE_ARCHIVE:-} ]]; then
        tar -C "$repo/projects/20-collections-system-roles/solution/content/external" \
            -czf "$role_archive" ex294_local_notice
    fi
    bash install-content.sh "$EX294_TEST_COLLECTIONS" "$role_archive"
    ansible-galaxy collection list --format json | python3 -c '
import json, sys
local = next(value for path, value in json.load(sys.stdin).items() if "/.local/collections/" in path)
assert local["ansible.posix"]["version"] == "1.6.2"
assert local["community.general"]["version"] == "10.7.0"
'
else
    tar -C "$repo/projects/20-collections-system-roles/solution/content/external" \
        -czf "$work/resources/ex294_local_notice.tar.gz" ex294_local_notice
    ansible-galaxy role install --no-deps -p .local/roles "$work/resources/ex294_local_notice.tar.gz"
    export ANSIBLE_COLLECTIONS_PATH="$repo/.local/collections:${EX294_STATIC_COLLECTIONS_PATH:-$HOME/.ansible/collections}:/usr/share/ansible/collections"
    printf 'Collections locales préinstallées utilisées pour le contrôle statique.\n'
fi
ansible --version | grep -Fx "  config file = $workspace/ansible.cfg"
ansible-inventory --graph
ansible-playbook --list-hosts site.yml | tee "$work/scope"
for host in web01 web02 infra01; do
    grep -Eq "^ +$host$" "$work/scope"
done
find . -path './.local' -prune -o -type l -print > "$work/links"
test ! -s "$work/links"
test ! -e exams && test ! -e .git && test ! -e .lab
for playbook in site.yml verify.yml variables.yml tests/local-roles.yml; do
    ansible-playbook --syntax-check "$playbook"
done
mapfile -d '' -t role_tasks < <(find roles tasks -name '*.yml' -type f -print0)
ansible-lint --offline -c "$repo/.ansible-lint" site.yml verify.yml variables.yml tests/local-roles.yml "${role_tasks[@]}"

# Aucun SSH n’est tenté. La restriction est refusée avant le contrôle du marqueur.
if ansible-playbook site.yml --limit web01 > "$work/refusal" 2>&1; then
    printf 'La sélection partielle aurait dû être refusée.\n' >&2
    exit 1
fi
grep -Fq 'Périmètre entreprise refusé' "$work/refusal"

ansible-playbook variables.yml > "$work/variables"
grep -Fq 'Portail du quai nord | formation | web01 | nord' "$work/variables"
grep -Fq 'Portail régional | formation | web02 | sud' "$work/variables"
ansible-navigator run variables.yml -m stdout --osc4 false \
    -e enterprise_web_title=Recette > "$work/navigator"
grep -Fq 'Recette | formation | web01 | nord' "$work/navigator"
grep -Fq 'Recette | formation | web02 | sud' "$work/navigator"

# Tester le dernier repli avec un véritable inventaire local privé et indépendant.
printf '[webservers]\nfixture enterprise_environment=test enterprise_site=local\n' > "$work/fallback"
ansible-playbook -i "$work/fallback" variables.yml > "$work/defaults"
grep -Fq 'Portail entreprise | test | fixture | local' "$work/defaults"
for pass in first replay; do
    ansible-playbook tests/local-roles.yml -i inventories/hosts.yml -i localhost, \
        -e "enterprise_fixture_directory=$work/out" > "$work/roles-$pass"
done
grep -Eq 'changed=0 .*failed=0' "$work/roles-replay"
grep -Fx 'Inventaire recette · localhost' "$work/out/notice.txt"
python3 - "$work/out" <<'PY'
import json
from pathlib import Path
import platform
import sys
root = Path(sys.argv[1])
hardware = json.loads((root / "hardware.json").read_text())
assert hardware["architecture"] == platform.machine()
assert hardware["noyau"] == platform.release()
assert all(type(hardware[key]) is int and hardware[key] > 0 for key in ("vcpus", "mem_mib"))
services = json.loads((root / "services.json").read_text())
assert services["site"] == "local" and services["environnement"] == "recette"
PY
python3 - "$work/out" <<'PY'
from pathlib import Path
import sys
sys.path.insert(0, "checks/files")
from verify_exports import verify_exports

root = Path(sys.argv[1])
export = (root / "enterprise.exports").read_text()
clients = ["192.168.56.11", "192.168.56.12"]
verify_exports(export, "/srv/ex294-enterprise-feed", clients)
try:
    verify_exports(export.replace("(ro,", "(rw,", 1), "/srv/ex294-enterprise-feed", clients)
except ValueError as error:
    assert "ro par le serveur" in str(error)
else:
    raise AssertionError("Une exportation serveur en rw a été acceptée.")
assert (root / "catalog.txt").read_text().splitlines() == [
    "environnement=recette", "infra01=siège", "web01=nord", "web02=sud",
]
PY

# Créer le Vault selon le chemin documenté. La preuve compare le digest sans sortir le jeton.
umask 077
python3 -c 'import secrets; print(secrets.token_hex(24))' > "$work/vault-pass"
bash prepare-vault.sh "$work/jeton.yml" "enterprise@$work/vault-pass"
grep -q '^\$ANSIBLE_VAULT' "$work/jeton.yml"
ansible-vault view --vault-id "enterprise@$work/vault-pass" "$work/jeton.yml" |
    python3 -c 'import re,sys,yaml; assert re.fullmatch("[a-f0-9]{64}", yaml.safe_load(sys.stdin)["enterprise_vault_token"])'

# Vérifier la restauration puis le rejet d’une archive dont la fin gzip est tronquée.
mkdir -- "$work/input" "$work/archive"
printf 'un catalogue de test\n' > "$work/input/catalog.txt"
backup=roles/enterprise_backup/files/backup.sh
[[ $(bash "$backup" "$work/input" "$work/archive") == UPDATED ]]
[[ $(bash "$backup" "$work/input" "$work/archive") == UNCHANGED ]]
tar -xOzf "$work/archive/catalog.tar.gz" catalog.txt | cmp - "$work/input/catalog.txt"
good=$(python3 checks/files/read_archive.py "$work/archive/catalog.tar.gz")
[[ $good == "$(sha256sum "$work/input/catalog.txt" | cut -d ' ' -f1)" ]]
truncate -s -4 "$work/archive/catalog.tar.gz"
[[ -z $(python3 checks/files/read_archive.py "$work/archive/catalog.tar.gz") ]]
printf '%s\n' 'OK · Entreprise portée dans un chemin avec espaces, rôles, variables, Vault et restauration'
