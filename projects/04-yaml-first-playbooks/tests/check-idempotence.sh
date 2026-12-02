#!/usr/bin/env bash
set -euo pipefail

project=projects/04-yaml-first-playbooks
deployment=${1:-"$project/solution/site.yml"}
if (( $# > 0 )); then shift; fi

# Tous les paramètres après le chemin sont transmis à l'application et au test.
# L'inventaire, la limite et les variables doivent rester identiques entre passages.
export ANSIBLE_NOCOLOR=1 ANSIBLE_STDOUT_CALLBACK=default
work=$(mktemp)
trap 'rm -f -- "$work"' EXIT

ansible-playbook "$deployment" "$@"
ansible-playbook "$deployment" "$@" | tee "$work"
python - "$work" <<'PY'
import re
import sys
from pathlib import Path

log = Path(sys.argv[1]).read_text()
if "PLAY RECAP" not in log:
    sys.exit("Récapitulatif Ansible absent")
recap = log.rsplit("PLAY RECAP", 1)[1]
hosts = re.findall(r"^\s*(\S+)\s*:\s+ok=(\d+)\s+changed=(\d+)\s+unreachable=(\d+)\s+failed=(\d+)", recap, re.M)
if not hosts or any(int(ok) == 0 or any(map(int, (changed, unreachable, failed))) for _, ok, changed, unreachable, failed in hosts):
    sys.exit("Échec du contrôle d’idempotence. Consultez le récapitulatif.")
print("OK · deuxième passage sans adaptation sur " + ", ".join(host for host, *_ in hosts))
PY
ansible-playbook "$project/tests/verify.yml" "$@"
