#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export ANSIBLE_CONFIG="$PWD/ansible.cfg"

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -m 0700 -- "$work/hosts" "$work/archive" "$work/role-out"

ansible-playbook -i localhost, projects/05-variables-facts/micro-labs/hardware.yml

hosts=projects/09-files-jinja2/micro-labs
ansible-playbook -i "$hosts/hosts-inventory.yml" "$hosts/hosts.yml" -e "p09_hosts_dir=$work/hosts"
ansible-playbook -i "$hosts/hosts-inventory.yml" "$hosts/hosts.yml" \
    -e "p09_hosts_dir=$work/hosts" | tee "$work/hosts-replay.log"
grep -F 'changed=0' "$work/hosts-replay.log"
cat > "$work/hosts.expected" <<'EOF'
127.0.0.1 localhost
# BEGIN EX294 L3 INVENTORY
# Réseau de laboratoire rendu pour localhost
192.0.2.21 alpha.lab.ex294.test
192.0.2.23 stockage.lab.ex294.test
# END EX294 L3 INVENTORY
EOF
cmp "$work/hosts.expected" "$work/hosts/hosts"

accounts=projects/12-users-groups/micro-labs/accounts.yml
ansible-playbook -i inventories/lab/hosts.yml "$accounts"
ansible-playbook -i inventories/lab/hosts.yml "$accounts" -e '{"p12_l3_retire":true}'

ln -s -- "$work/hosts" "$work/link"
if ansible-playbook -i "$hosts/hosts-inventory.yml" "$hosts/hosts.yml" \
    -e "p09_hosts_dir=$work/link" > "$work/link.log" 2>&1 ||
    ! grep -Fq 'Périmètre temporaire refusé' "$work/link.log"; then
    cat "$work/link.log" >&2
    exit 1
fi
# Un nom en double doit être refusé avant la première écriture dans un autre dossier.
mkdir -m 0700 "$work/duplicate"
sed 's/stockage.lab.ex294.test/alpha.lab.ex294.test/' "$hosts/hosts-inventory.yml" > "$work/duplicate.yml"
if ansible-playbook -i "$work/duplicate.yml" "$hosts/hosts.yml" \
    -e "p09_hosts_dir=$work/duplicate" > "$work/duplicate.log" 2>&1 ||
    ! grep -Fq 'Refuser les noms en double' "$work/duplicate.log" ||
    [[ -e "$work/duplicate/hosts" ]]; then
    cat "$work/duplicate.log" >&2
    exit 1
fi

archive=projects/17-backup-scheduling/micro-labs/archive.yml
printf 'Catalogue de test\n\n' > "$work/archive/catalog.txt"
ansible-playbook -i localhost, "$archive" -e "p17_archive_dir=$work/archive"
ansible-playbook -i localhost, "$archive" -e "p17_archive_dir=$work/archive" | tee "$work/archive-replay.log"
grep -F 'changed=0' "$work/archive-replay.log"
printf 'Catalogue actualisé\n' > "$work/archive/catalog.txt"
ansible-playbook -i localhost, "$archive" -e "p17_archive_dir=$work/archive"
[[ $(tar -tzf "$work/archive/catalog.tar.gz") == catalog.txt ]]
tar -xOzf "$work/archive/catalog.tar.gz" catalog.txt | cmp - "$work/archive/catalog.txt"
[[ $(stat -c '%a' "$work/archive/catalog.tar.gz") == 600 ]]

# Construire des variantes invalides indépendamment du module de déploiement.
python3 - "$work/archive" <<'PY'
from pathlib import Path
import sys
import tarfile

root = Path(sys.argv[1])
original = (root / "catalog.tar.gz").read_bytes()
(root / "truncated.gz").write_bytes(original[:-4])
with tarfile.open(root / "extra.gz", "w:gz") as archive:
    archive.add(root / "catalog.txt", arcname="catalog.txt")
    archive.add(root / "catalog.txt", arcname="extra.txt")
with tarfile.open(root / "symlink.gz", "w:gz") as archive:
    member = tarfile.TarInfo("catalog.txt")
    member.type = tarfile.SYMTYPE
    member.linkname = "unrelated.txt"
    archive.addfile(member)
PY
for bad in truncated extra symlink; do
    cp -- "$work/archive/$bad.gz" "$work/archive/catalog.tar.gz"
    ansible-playbook -i localhost, "$archive" -e "p17_archive_dir=$work/archive"
    [[ $(tar -tzf "$work/archive/catalog.tar.gz") == catalog.txt ]]
    tar -xOzf "$work/archive/catalog.tar.gz" catalog.txt | cmp - "$work/archive/catalog.txt"
done
cp -- "$work/archive/catalog.tar.gz" "$work/archive/expected.gz"
chmod 0644 "$work/archive/catalog.tar.gz"
ansible-playbook -i localhost, "$archive" -e "p17_archive_dir=$work/archive"
cmp "$work/archive/expected.gz" "$work/archive/catalog.tar.gz"
[[ $(stat -c '%a' "$work/archive/catalog.tar.gz") == 600 ]]
printf '%s\n' 'OK · archive tronquée, surnuméraire et symbolique réparées, mode rétabli'

role_project=projects/20-collections-system-roles
tar -C "$role_project/solution/content/external" -czf "$work/ex294_local_notice.tar.gz" ex294_local_notice
cat > "$work/requirements.yml" <<EOF
---
roles:
  - name: ex294_local_notice
    src: "$work/ex294_local_notice.tar.gz"
EOF
ansible-galaxy role install -r "$work/requirements.yml" -p "$work/roles"
export ANSIBLE_ROLES_PATH="$work/roles"
ansible-playbook -i localhost, "$role_project/micro-labs/external.yml" \
    -e "ex294_local_notice_dir=$work/role-out" -e '{"ex294_local_notice_message":"Notice hors ligne"}'
ansible-playbook -i localhost, "$role_project/micro-labs/external.yml" \
    -e "ex294_local_notice_dir=$work/role-out" -e '{"ex294_local_notice_message":"Notice hors ligne"}' \
    | tee "$work/role-replay.log"
grep -F 'changed=0' "$work/role-replay.log"
printf 'Notice hors ligne\n' | cmp - "$work/role-out/notice.txt"

for atelier in web network; do
    (
        export TMPDIR="$work"
        project=$(bash projects/24-enterprise-infrastructure/solution/prepare-atelier.sh "$atelier")
        export ANSIBLE_CONFIG="$project/ansible.cfg"
        ansible --version | grep -Fx "  config file = $ANSIBLE_CONFIG"
        ansible-config dump --only-changed > "$project/effective.log"
        grep -F "DEFAULT_HOST_LIST($ANSIBLE_CONFIG)" "$project/effective.log"
        grep -F "$project/inventory.yml" "$project/effective.log"
        grep -F "HOST_KEY_CHECKING($ANSIBLE_CONFIG) = True" "$project/effective.log"
        for play in solution tests; do
            ansible-playbook "$project/$play.yml" -e "atelier_repo=$PWD" --syntax-check
            ansible-playbook "$project/$play.yml" -e "atelier_repo=$PWD" --list-hosts > "$project/$play.log"
            for host in web01 web02 infra01; do
                grep -Eq "^[[:space:]]+$host$" "$project/$play.log"
            done
        done
    )
done

printf '%s\n' 'OK · rapports, fichier hosts, sélection des comptes, archive et rôle externe du lot 3'
