#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "$0")/../.." && pwd -P)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
umask 077
export ANSIBLE_NOCOLOR=1 ANSIBLE_HOST_KEY_CHECKING=True
export GIT_ALLOW_PROTOCOL=file GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
cd -- "$repo"

# Aurore. Le bare, l’installation et les deux clones restent locaux.
source_collection=projects/20-collections-system-roles/solution/content/collection
ansible-galaxy collection build "$source_collection" --output-path "$work"
archive="$work/labops-training-1.0.0.tar.gz"
bash exams/exam-06/setup/prepare.sh "$work/06" "$archive"
test ! -e "$work/06/consignes/rubric.json" && test ! -e "$work/06/consignes/solution"
git clone "$work/06/origin.git" "$work/clone"
(
    cd -- "$work/clone"
    git switch -c atelier/aurore
    install -d inventories .lab
    cp -- "$repo/exams/exam-06/solution/"{ansible.cfg,ansible-navigator.yml,runtime.yml} .
    cp -- "$repo/exams/exam-06/solution/inventory.yml" inventories/aurore.yml
    unset ANSIBLE_CONFIG ANSIBLE_NAVIGATOR_CONFIG ANSIBLE_COLLECTIONS_PATH
    ansible-config dump --only-changed | grep -F "$PWD/ansible.cfg"
    ansible-navigator inventory -m stdout --graph --osc4 false > "$work/graph"
    grep -F webservers "$work/graph"
    ansible-galaxy collection install --offline --no-deps -p ./collections "$archive"
    git add -- ansible.cfg ansible-navigator.yml inventories/aurore.yml runtime.yml
    git diff --cached --check
    git -c user.name='Opérateur EX294' -c user.email=ex294@example.invalid commit -m 'Préparer le runtime Aurore'
    git push -u origin atelier/aurore
    bash "$repo/exams/exam-06/check-controller.sh" "$work/06/origin.git" "$(git rev-parse origin/main)"
    git rev-parse HEAD > "$work/sha"
)
git clone --branch atelier/aurore "$work/06/origin.git" "$work/rejeu"
(
    cd -- "$work/rejeu"
    test "$(git rev-parse HEAD)" = "$(<"$work/sha")"
    unset ANSIBLE_CONFIG ANSIBLE_NAVIGATOR_CONFIG
    ansible-navigator run runtime.yml -i localhost, -m stdout --pae false --osc4 false > "$work/runtime"
    grep -F '2.16.15' "$work/runtime"
)

# Méridien. Préparer un Vault synthétique et comparer les références sans les afficher.
printf '%s\n' 'mot-de-passe-de-fixture-temporaire-EX294' > "$work/vault-pass"
bash exams/exam-07/setup/prepare.sh "$work/07" /dev/disk/by-id/ex294-fixture \
    "parcel@$work/vault-pass" file:///srv/ex294-fixture
ansible-vault view --vault-id "parcel@$work/vault-pass" "$work/07/candidate/resources/parcel-vault.yml" | \
    python3 -c 'import sys,json,hashlib; hashes=json.load(sys.stdin)["parcel_hashes"]; p=json.load(open(sys.argv[1])); assert all(hashlib.sha256(v.encode()).hexdigest()==p[k+"_sha256"] for k,v in hashes.items())' \
    "$work/07/operator/proof.json"
test ! -e "$work/07/candidate/operator"
mkdir -- "$work/report" "$work/report-data"
cp -R -- exams/exam-07/solution/{templates,tasks} "$work/report/"
cat > "$work/report/inventory.yml" <<'YAML'
---
managed:
  hosts:
    web02:
      ansible_host: 192.168.56.12
      ansible_connection: local
YAML
cat > "$work/report/play.yml" <<YAML
---
- name: Exécuter le rendu Méridien dans une fixture locale
  hosts: managed
  gather_facts: true
  vars:
    parcel_output: "$work/report-data"
    parcel_contacts: {web01: quai-nord}
  tasks:
    - name: Appliquer les tâches de rendu du corrigé
      ansible.builtin.import_tasks: tasks/report.yml
YAML
ansible-playbook -i "$work/report/inventory.yml" "$work/report/play.yml" > "$work/rapport.log"
python3 exams/native_probe.py hardware "$work/report-data/hardware.json" web02 facts
python3 exams/native_probe.py hardware "$work/report-data/hardware.json" web02 kernel
grep -F '"contact": "plateforme"' "$work/report-data/hardware.json"
grep -Fx '192.168.56.12 web02.meridien.test' "$work/report-data/hosts"
mkdir -- "$work/meridien-source" "$work/meridien-archive"
printf 'Inventaire des lots Méridien\n' > "$work/meridien-source/catalog.txt"
backup=projects/17-backup-scheduling/solution/files/backup.sh
test "$(bash "$backup" "$work/meridien-source" "$work/meridien-archive")" = UPDATED
python3 exams/native_probe.py archive "$work/meridien-archive/catalog.tar.gz" 'Inventaire des lots Méridien'
test "$(bash "$backup" "$work/meridien-source" "$work/meridien-archive")" = UNCHANGED

# Sillage. L’entrée cassée donne 42, le bloc répare puis converge avec le rôle installé hors ligne.
bash exams/exam-08/setup/prepare.sh "$work/08"
test ! -e "$work/08/setup" && test ! -e "$work/08/rubric.json"
mkdir -- "$work/sillage-data"
cat > "$work/roles.yml" <<YAML
---
- name: sillage_receipt
  src: "$work/08/resources/sillage-receipt-1.0.0.tar.gz"
YAML
ansible-galaxy role install --no-deps -r "$work/roles.yml" -p "$work/roles"
printf '{"mode":"service","revision":"8"}\n' > "$work/sillage-data/policy.json"
cat > "$work/repair.yml" <<YAML
---
- name: Rejouer la récupération et le rôle dans la fixture privée
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    sillage_output: "$work/sillage-data"
    sillage_reader: "$repo/exams/exam-08/starter/inspect_policy.py"
    sillage_wave: sillage-8
  tasks:
    - name: Appliquer le bloc de reprise du corrigé
      ansible.builtin.import_tasks: "$repo/exams/exam-08/solution/tasks/policy.yml"
    - name: Exécuter le rôle installé depuis le tarball
      ansible.builtin.include_role:
        name: sillage_receipt
YAML
export ANSIBLE_ROLES_PATH="$work/roles"
ansible-playbook -i localhost, "$work/repair.yml" > "$work/recovery"
grep -E 'rescued=1' "$work/recovery"
ansible-playbook -i localhost, "$work/repair.yml" > "$work/stable"
grep -E 'changed=0 .*failed=0 .*rescued=0' "$work/stable"
grep -Fx 'profile=service' "$work/sillage-data/audit" || { sed -n l "$work/sillage-data/audit"; exit 1; }
check=exams/exam-08/starter/check-receipt.sh
bash -n "$check"
bash "$check" "$work/sillage-data/receipt"
printf 'reprise=ancienne\n' > "$work/old"
for pair in absent:2 old:3; do
    result=0
    bash "$check" "$work/${pair%:*}" || result=$?
    test "$result" = "${pair#*:}"
done
printf '%s\n' 'OK · Aurore Git et Navigator, Méridien rapport et Vault, Sillage reprise et rôle local'
