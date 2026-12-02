#!/usr/bin/env bash
set -euo pipefail

deployment="$1"
verification="$2"
shift 2
export ANSIBLE_NOCOLOR=1 ANSIBLE_STDOUT_CALLBACK=default
recap=$(mktemp)
trap 'rm -f -- "$recap"' EXIT

ansible-playbook "$deployment" "$@"
ansible-playbook "$deployment" "$@" | tee "$recap"
python3 - "$recap" <<'PY'
import re
import sys
from pathlib import Path

log = Path(sys.argv[1]).read_text()
if "PLAY RECAP" not in log:
    sys.exit("Récapitulatif Ansible absent")
rows = re.findall(
    r"^\s*(\S+)\s*:\s+ok=(\d+)\s+changed=(\d+)\s+unreachable=(\d+)\s+failed=(\d+)",
    log.rsplit("PLAY RECAP", 1)[1], re.M,
)
if not rows or any(int(ok) == 0 or any(map(int, (changed, unreachable, failed)))
                   for _, ok, changed, unreachable, failed in rows):
    sys.exit("Échec du contrôle de convergence au second passage")
print("Convergence vérifiée :", ", ".join(host for host, *_ in rows))
PY
ansible-playbook "$verification" "$@"
