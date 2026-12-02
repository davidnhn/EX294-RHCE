#!/usr/bin/env bash
set -euo pipefail
umask 077
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."
install -d -m 0700 .lab
vault_id=${1:-train@prompt}
[[ $# -le 1 && $vault_id == train@* ]]
vault=.lab/exam04-vault.yml
proof=.lab/exam04-proof.json
if [[ -e $vault || -e $proof ]]; then
    printf 'Les fichiers de cette séance existent déjà. Conservez-les ensemble.\n' >&2
    exit 1
fi
stage=$(mktemp -d .lab/exam04.XXXXXX)
trap 'rm -f -- "$stage/value.yml" "$stage/vault.yml" "$stage/proof.json"; rmdir -- "$stage"' EXIT

# Les opérateurs distribuent le fichier chiffré et gardent le secret hors des sorties.
python3 - "$stage" <<'PY'
import hashlib
import json
from pathlib import Path
import secrets
import sys

stage = Path(sys.argv[1])
value = secrets.token_hex(24)
(stage / "value.yml").write_text(f"p21_secret: '{value}'\n", encoding="utf-8")
digest = hashlib.sha256((value + "\n").encode()).hexdigest()
(stage / "proof.json").write_text(json.dumps({"vault_sha256": digest}) + "\n", encoding="utf-8")
PY
ansible-vault encrypt --vault-id "$vault_id" --output "$stage/vault.yml" "$stage/value.yml"
mv -- "$stage/vault.yml" "$vault"
mv -- "$stage/proof.json" "$proof"
printf 'Matériel chiffré et fichier de preuve prêts pour la séance.\n'
