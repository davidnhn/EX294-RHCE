#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export ANSIBLE_CONFIG="$PWD/ansible.cfg"
export EX294_STATIC_COLLECTIONS_PATH="${ANSIBLE_COLLECTIONS_PATH:-}"

yamllint .github .ansible-lint ansible-navigator.yml requirements.yml inventories lab projects exams scripts/tests/offline-content.yml

# Les imports et l'inventaire ont leurs propres formats. Vérifier la syntaxe des
# points d'entrée au premier niveau, puis passer les tâches au lint.
shopt -s nullglob
playbooks=(projects/*/{starter,solution,tests}/*.yml
    projects/*/micro-labs/{playbook,transition,hardware,hosts,accounts,archive,external}.yml
    exams/probe.yml exams/exam-*/setup/{seed,site}.yml exams/exam-*/solution/{site,runtime,bootstrap}.yml)
for playbook in "${playbooks[@]}"; do
    ansible-playbook --syntax-check "$playbook"
done
ansible-lint --offline "${playbooks[@]}" lab/tasks/*.yml
while IFS= read -r -d '' script; do
    bash -n "$script"
done < <(find projects scripts exams -type f -name '*.sh' -print0)
python3 -m unittest discover -s exams/tests
python3 exams/tests/check-probe.py
bash exams/tests/check-new-subjects.sh
python3 -m unittest discover -s scripts/tests
python3 -m unittest discover -s projects/15-storage-lvm/tests
python3 projects/15-storage-lvm/tests/check-preflight.py
python3 -m unittest discover -s projects/16-nfs-network/tests
python3 scripts/audit-curriculum.py
bash scripts/test-scenarios.sh
bash scripts/test-runtimes.sh
bash scripts/test-enterprise.sh

work=$(mktemp -d)
trap 'rm -f -- "$work/services.txt" "$work/guard.ini" "$work/"*.err "$work/"*.log
      rm -rf -- "$work/micro-08" "$work/micro-09" "$work/micro-17" "$work/micro-19" "$work/micro-21"
      rmdir -- "$work"' EXIT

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
ansible-playbook -i localhost, projects/07-error-handling/micro-labs/playbook.yml
ansible-playbook -i localhost, projects/07-error-handling/micro-labs/playbook.yml \
    -e '{"p07_micro_invalid":true}'

mkdir -m 0700 -- "$work/micro-08" "$work/micro-09"
ansible-playbook -i localhost, projects/08-handlers-services/micro-labs/playbook.yml \
    -e "p08_micro_dir=$work/micro-08" | tee "$work/handler-first.log"
[[ $(grep -c '^RUNNING HANDLER' "$work/handler-first.log") == 1 ]]
ansible-playbook -i localhost, projects/08-handlers-services/micro-labs/playbook.yml \
    -e "p08_micro_dir=$work/micro-08" | tee "$work/handler-replay.log"
grep -F 'changed=0' "$work/handler-replay.log"

ansible-playbook -i localhost, projects/09-files-jinja2/micro-labs/playbook.yml \
    -e "p09_micro_dir=$work/micro-09"
printf 'active=alpha\n' | cmp - "$work/micro-09/catalog.txt"
grep -Fx 'preserve=operator' "$work/micro-09/legacy.conf"
grep -Fx 'feature=on' "$work/micro-09/legacy.conf"
ansible-playbook -i localhost, projects/09-files-jinja2/micro-labs/playbook.yml \
    -e "p09_micro_dir=$work/micro-09" | tee "$work/files-replay.log"
grep -F 'changed=0' "$work/files-replay.log"

ansible-playbook -i localhost, projects/10-playbook-reuse/micro-labs/playbook.yml \
    | tee "$work/import.log"
grep -F 'fragment=statique' "$work/import.log"
ansible-playbook -i localhost, projects/10-playbook-reuse/micro-labs/playbook.yml \
    --tags variante -e '{"p10_micro_variant":true}' | tee "$work/include.log"
grep -F 'fragment=dynamique' "$work/include.log"
if grep -Fq 'fragment=statique' "$work/include.log"; then
    printf '%s\n' 'Le tag variante a aussi exécuté le fragment statique.' >&2
    exit 1
fi

# Exercer le script d'archive sans démarrer de service ni toucher à la VM.
mkdir -p -- "$work/micro-17/src" "$work/micro-17/dest"
backup=projects/17-backup-scheduling/solution/files/backup.sh
printf 'catalogue initial\n' > "$work/micro-17/src/catalog.txt"
[[ $(bash "$backup" "$work/micro-17/src" "$work/micro-17/dest") == UPDATED ]]
[[ $(bash "$backup" "$work/micro-17/src" "$work/micro-17/dest") == UNCHANGED ]]
printf 'catalogue modifié\n' > "$work/micro-17/src/catalog.txt"
[[ $(bash "$backup" "$work/micro-17/src" "$work/micro-17/dest") == UPDATED ]]
tar -xOzf "$work/micro-17/dest/catalog.tar.gz" catalog.txt | cmp - "$work/micro-17/src/catalog.txt"
printf 'OK · archive créée, rejouée, modifiée et restaurée\n'

mkdir -m 0700 -- "$work/micro-19" "$work/micro-21"
ansible-playbook -i localhost, projects/19-custom-roles/micro-labs/playbook.yml \
    -e "p19_micro_dir=$work/micro-19"
ansible-playbook -i localhost, projects/19-custom-roles/micro-labs/playbook.yml \
    -e "p19_micro_dir=$work/micro-19" -e p19_micro_profile=campus

# La fixture et les sources de mot de passe n'existent que dans le dossier temporaire.
vault_sample=valeur-synthetique-de-controle-ex294
(
    umask 077
    printf 'sample: %s\n' "$vault_sample" > "$work/micro-21/exercise.yml"
    python3 -c 'import secrets; print(secrets.token_hex(24))' > "$work/micro-21/first"
    python3 -c 'import secrets; print(secrets.token_hex(24))' > "$work/micro-21/next"
)
ansible-vault encrypt --vault-id "first@$work/micro-21/first" "$work/micro-21/exercise.yml"
ansible-playbook -i localhost, projects/21-ansible-vault/micro-labs/playbook.yml \
    -e "p21_micro_dir=$work/micro-21" --vault-id "first@$work/micro-21/first" --diff \
    | tee "$work/vault-first.log"
ansible-vault rekey --vault-id "first@$work/micro-21/first" \
    --new-vault-id "next@$work/micro-21/next" "$work/micro-21/exercise.yml"
ansible-playbook -i localhost, projects/21-ansible-vault/micro-labs/playbook.yml \
    -e "p21_micro_dir=$work/micro-21" --vault-id "next@$work/micro-21/next" --diff \
    | tee "$work/vault-rekey.log"
grep -F 'changed=0' "$work/vault-rekey.log"
if grep -Fq -- "$vault_sample" "$work/vault-first.log" "$work/vault-rekey.log"; then
    printf '%s\n' 'Une valeur de fixture Vault apparaît dans les résultats.' >&2
    exit 1
fi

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
