#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export ANSIBLE_CONFIG="$PWD/ansible.cfg"

yamllint .github .ansible-lint ansible-navigator.yml requirements.yml inventories lab projects exams

# Les imports et l'inventaire ont leurs propres formats. Vérifier la syntaxe des
# points d'entrée au premier niveau, puis passer les tâches au lint.
shopt -s nullglob
playbooks=(projects/*/{starter,solution,tests}/*.yml projects/*/micro-labs/{playbook,transition}.yml
    exams/probe.yml exams/exam-*/{setup,solution}/*.yml)
for playbook in "${playbooks[@]}"; do
    ansible-playbook --syntax-check "$playbook"
done
ansible-lint --offline "${playbooks[@]}" lab/tasks/assert-managed.yml
while IFS= read -r -d '' script; do
    bash -n "$script"
done < <(find projects scripts exams -type f -name '*.sh' -print0)
python3 -m unittest discover -s exams/tests
python3 -m unittest discover -s scripts/tests
python3 -m unittest discover -s projects/15-storage-lvm/tests
python3 projects/15-storage-lvm/tests/check-preflight.py
python3 -m unittest discover -s projects/16-nfs-network/tests
python3 scripts/audit-curriculum.py

work=$(mktemp -d)
trap 'rm -f -- "$work/services.txt" "$work/guard.ini" "$work/"*.err; rmdir -- "$work"' EXIT

bash projects/02-ansible-configuration/tests/check-inventory.sh
ansible-playbook -i localhost, projects/02-ansible-configuration/solution/playbook.yml

ansible-playbook -i localhost, projects/04-yaml-first-playbooks/micro-labs/playbook.yml
ansible-playbook -i projects/05-variables-facts/micro-labs/inventory.yml \
    projects/05-variables-facts/micro-labs/playbook.yml --limit report01
ansible-playbook -i projects/05-variables-facts/micro-labs/inventory.yml \
    projects/05-variables-facts/micro-labs/playbook.yml --limit report01 \
    -e p05_micro_enabled=false -e '{"p05_micro_expected_raw":true,"p05_micro_expected_bool":false}'
ansible-playbook -i projects/05-variables-facts/micro-labs/inventory.yml \
    projects/05-variables-facts/micro-labs/playbook.yml --limit report01 \
    -e '{"p05_micro_enabled":false,"p05_micro_expected_raw":false,"p05_micro_expected_bool":false,"p05_scope_value":"reserve"}'
ansible-playbook -i projects/06-loops-conditionals/micro-labs/inventory.yml \
    projects/06-loops-conditionals/micro-labs/playbook.yml
ansible-playbook -i localhost, projects/06-loops-conditionals/micro-labs/transition.yml

printf '%s\n' 'sshd active' 'httpd inactive' > "$work/services.txt"
bash projects/01-rhcsa-assessment/tests/check-report.sh \
    projects/01-rhcsa-assessment/solution/report.sh "$work/services.txt"

# Les fixtures doivent échouer pour la raison attendue, avec le bon message.
expect_failure() {
    local log=$1 message=$2
    shift 2
    if "$@" > "$log" 2>&1 || ! grep -Fq -- "$message" "$log"; then
        cat "$log" >&2
        printf 'Échec attendu : %s\n' "$message" >&2
        return 1
    fi
    printf 'OK · échec attendu : %s\n' "$message"
}

expect_failure "$work/group.err" 'Membres webservers' \
    bash projects/02-ansible-configuration/tests/check-inventory.sh \
    projects/02-ansible-configuration/broken-examples/wrong-group.yml
expect_failure "$work/module.err" 'ansible.builtin.coppy' \
    ansible-playbook --syntax-check projects/04-yaml-first-playbooks/broken-examples/missing-module.yml
expect_failure "$work/retry.err" 'FAILED - RETRYING' \
    ansible-playbook -i projects/06-loops-conditionals/micro-labs/inventory.yml \
    projects/06-loops-conditionals/micro-labs/playbook.yml --limit micro-web01 \
    -e "p06_micro_probe=$work/fichier-absent"
expect_failure "$work/report.err" 'Sortie inattendue' \
    bash projects/01-rhcsa-assessment/tests/check-report.sh \
    projects/01-rhcsa-assessment/broken-examples/report.sh "$work/services.txt"
expect_failure "$work/guard.err" 'Confirmez le redémarrage' \
    ansible-playbook projects/00-lab-environment/tests/reboot-managed.yml --limit web01
printf '[managed]\nvalidation_local ansible_connection=local ansible_become=false\n' > "$work/guard.ini"
expect_failure "$work/identity.err" 'Identité de laboratoire refusée' \
    ansible-playbook -i "$work/guard.ini" projects/03-ssh-bootstrap/solution/bootstrap.yml
expect_failure "$work/sudoers.err" 'syntax error' \
    env LC_ALL=C visudo -cf projects/03-ssh-bootstrap/broken-examples/sudoers.txt
expect_failure "$work/storage.err" 'lien by-id requis' \
    python3 projects/15-storage-lvm/solution/files/inspect_disk.py /dev/sda
