#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
reboot=false
if [[ ${1:-} == --reboot ]]; then
    reboot=true
    shift
fi
enterprise=projects/24-enterprise-infrastructure
rebooter=projects/00-lab-environment/tests/reboot-managed.yml

# Utiliser seulement des options de connexion, d'inventaire et des extra-vars.
# Le play de contrôle de périmètre s'exécute avant toute écriture distante.
ansible-playbook projects/03-ssh-bootstrap/tests/verify.yml "$@"
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 \
    "$enterprise/solution/site.yml" "$enterprise/tests/verify.yml" "$@"

if $reboot; then
    # Redémarrer le serveur de partage avant les clients NFS.
    ansible-playbook "$rebooter" "$@" --limit infra01 -e lab_reboot_confirm=true
    ansible-playbook "$rebooter" "$@" --limit webservers -e lab_reboot_confirm=true
    ansible-playbook "$enterprise/tests/verify.yml" "$@"
fi
