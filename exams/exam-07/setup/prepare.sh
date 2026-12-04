#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 4 || ! $2 =~ ^/dev/disk/by-id/[A-Za-z0-9._:+-]+$ || $3 != parcel@* || ! $4 =~ ^file:///[^[:space:]]+$ ]]; then
    printf 'Usage · %s NOUVEAU_DOSSIER LIEN_BY_ID_ATTESTE parcel@prompt URL_DEPOT_APPROUVEE\n' "$0" >&2
    exit 2
fi
exam=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
target=$1
umask 077
mkdir -- "$target"
bash "$exam/../prepare-candidate.sh" 07 "$target/candidate"
mkdir -- "$target/operator"
cp -- "$exam/../../projects/15-storage-lvm/solution/files/inspect_disk.py" "$target/candidate/resources/"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
ssh-keygen -q -t ed25519 -N '' -f "$work/parcel"
fingerprint=$(ssh-keygen -lf "$work/parcel.pub" -E sha256 | awk '{print $2}')
install -m 0644 -- "$work/parcel.pub" "$target/candidate/resources/parcel.pub"
python3 - "$work" "$target/operator" "$2" "$fingerprint" "$4" <<'PY'
import hashlib
import json
from pathlib import Path
import secrets
import subprocess
import sys

work, operator = map(Path, sys.argv[1:3])
hashes = {
    name: subprocess.check_output(["openssl", "passwd", "-6", "-stdin"],
                                  input=secrets.token_urlsafe(32) + "\n", text=True).strip()
    for name in ("ex294parcel", "ex294review")
}
proof = {f"{name}_sha256": hashlib.sha256(value.encode()).hexdigest() for name, value in hashes.items()}
proof.update(lvm_disk=sys.argv[3], parcel_key_fingerprint=sys.argv[4], parcel_repo_url=sys.argv[5])
(operator / "proof.json").write_text(json.dumps(proof) + "\n", encoding="utf-8")
# JSON est aussi valide comme entrée de variables YAML. Seul Vault quitte ce dossier.
(work / "vars.yml").write_text(json.dumps({"parcel_hashes": hashes}) + "\n", encoding="utf-8")
PY
ansible-vault encrypt --vault-id "$3" --output "$target/candidate/resources/parcel-vault.yml" "$work/vars.yml"
