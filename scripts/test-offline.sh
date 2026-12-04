#!/usr/bin/env bash
set -euo pipefail

if [[ ${1:-} == --help ]]; then
    printf '%s\n' 'Usage · test-offline.sh BUNDLE SHA256' \
        'À exécuter sous Linux dans un espace réseau jetable où seule lo existe.' \
        'L’installation se fait dans un venv et des chemins Galaxy temporaires.'
    exit
fi
if [[ $# != 2 ]]; then
    printf '%s\n' 'Indiquez BUNDLE et SHA256. Voir --help.' >&2
    exit 2
fi
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."; pwd -P)
bundle=$(cd -- "$1"; pwd -P)
reference=$2

# Exiger une vraie isolation avant de lancer les commandes de test.
python3 - <<'PY'
import errno
import socket

if {name for _, name in socket.if_nameindex()} != {"lo"}:
    raise SystemExit("Refus · le test exige un espace réseau isolé, avec seulement lo.")
try:
    socket.create_connection(("192.0.2.1", 443), timeout=2).close()
except OSError as error:
    if error.errno != errno.ENETUNREACH:
        raise
else:
    raise SystemExit("Connexion réseau inattendue.")
try:
    socket.getaddrinfo("pypi.org", 443)
except socket.gaierror:
    print("OK · TCP sans route et résolution DNS externe impossible")
else:
    raise SystemExit("Résolution externe inattendue.")
PY

bash "$repo/scripts/verify-offline.sh" "$bundle" --sha256 "$reference"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
relocated="$work/transfert sur support"
cp -a --reflink=auto -- "$bundle" "$relocated"
bash "$repo/scripts/install-offline.sh" "$relocated" "$work/installation" --sha256 "$reference"

export ANSIBLE_CONFIG="$repo/ansible.cfg" ANSIBLE_NAVIGATOR_CONFIG="$repo/ansible-navigator.yml"
export ANSIBLE_COLLECTIONS_PATH="$work/installation/collections"
export ANSIBLE_ROLES_PATH="$work/installation/roles" ANSIBLE_COLLECTIONS_SCAN_SYS_PATH=false
export ANSIBLE_NOCOLOR=1 ANSIBLE_HOST_KEY_CHECKING=True ANSIBLE_HOME="$work/ansible-home"
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_ALLOW_PROTOCOL=file
source "$work/installation/venv/bin/activate"
cd -- "$work"
for module in ansible.builtin.copy ansible.posix.authorized_key community.general.ini_file; do
    ansible-doc -j "$module" | python -c 'import json, sys; key = sys.argv[1]; print(key) if key in json.load(sys.stdin) else sys.exit(1)' "$module"
done
ansible-navigator doc community.general.ini_file -m stdout --ee false --osc4 false > "$work/navigator-doc.log"
grep -qF community.general.ini_file "$work/navigator-doc.log"
content="$work/content"
mkdir -m 0700 -- "$content"
ssh-keygen -q -t ed25519 -N '' -f "$content/fixture"
vars=$(python -c 'import json, sys; print(json.dumps(dict(offline_work=sys.argv[1], offline_user=sys.argv[2])))' "$content" "$(id -un)")
for pass in 1 2; do
    ansible-playbook -i localhost, "$repo/scripts/tests/offline-content.yml" -e "$vars" | tee "$work/pass-$pass.log"
done
grep -E 'localhost +: .*changed=0 .*unreachable=0 .*failed=0' "$work/pass-2.log"
grep -Fx 'enabled = yes' "$content/site.ini"
grep -Fx 'Collection locale' "$content/collection.txt"
grep -Fx 'Rôle autonome' "$content/notice.txt"
grep -F "$(cut -d ' ' -f 2 "$content/fixture.pub")" "$content/authorized_keys" >/dev/null

# Les micro-TP s'exécutent depuis une copie jetable et n'écrivent pas dans le dépôt.
for project in "$repo/projects/04-yaml-first-playbooks" "$repo/projects/05-variables-facts" "$repo/projects/06-loops-conditionals"; do
    cp -R -- "$project" "$work/${project##*/}"
    (
        cd -- "$work/${project##*/}/micro-labs"
        inventory=localhost,
        if [[ -f inventory.yml ]]; then inventory=inventory.yml; fi
        if [[ $project == */05-variables-facts ]]; then
            ansible-playbook -i "$inventory" playbook.yml --limit report01
        else
            ansible-playbook -i "$inventory" playbook.yml
        fi
    )
done
ansible-lint --offline "$work/04-yaml-first-playbooks/micro-labs/playbook.yml"
bash "$repo/projects/23-git-vscode/solution/git-lab.sh"

# Les cas négatifs utilisent une copie privée et chacun doit échouer avant
# la création d'une destination, y compris si un manifeste modifié est épinglé.
reject() {
    local sha=$1 message=$2
    if bash "$repo/scripts/install-offline.sh" "$relocated" "$work/refus" --sha256 "$sha" \
        > "$work/rejected.log" 2>&1 || [[ -e $work/refus ]] || ! grep -F "$message" "$work/rejected.log"; then
        cat "$work/rejected.log" >&2
        exit 1
    fi
}
reference_for() { sha256sum -- "$relocated/manifest.json" | cut -d ' ' -f 1; }
wheel=$(find "$relocated/wheels" -maxdepth 1 -name 'ansible_core-*.whl' -print -quit)
mv -- "$wheel" "$work/removed.whl"
reject "$reference" 'Ressource absente'
mv -- "$work/removed.whl" "$wheel"
archive="$relocated/collections/ansible-posix-1.6.2.tar.gz"
cp -- "$archive" "$work/posix.tar.gz"
printf 'Archive synthétique corrompue\n' > "$archive"
reject "$reference" 'Taille ou empreinte incorrecte'
mv -- "$work/posix.tar.gz" "$archive"
cp -- "$relocated/manifest.json" "$work/original.json"
printf '{"schema": 1}\n' > "$relocated/manifest.json"
reject "$(reference_for)" 'manifeste invalide'
python - "$work/original.json" "$relocated/manifest.json" <<'PY'
import json
import sys
from pathlib import Path

data = json.loads(Path(sys.argv[1]).read_text())
data["platform"]["machine"] = "architecture-inconnue"
Path(sys.argv[2]).write_text(json.dumps(data))
PY
reject "$(reference_for)" 'architecture incompatibles'
cp -- "$work/original.json" "$relocated/manifest.json"
printf -v wrong '%064d' 0
reject "$wrong" 'différent de la référence'
cp -- "$relocated/requirements.yml" "$work/requirements.original.yml"
python - "$relocated" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

bundle = Path(sys.argv[1])
lock = bundle / "requirements.yml"
requirements = json.loads(lock.read_text())
requirements["roles"][0]["src"] = "https://example.invalid/role.tar.gz"
lock.write_text(json.dumps(requirements))
manifest = bundle / "manifest.json"
data = json.loads(manifest.read_text())
entry = next(e for e in data["resources"] if e["path"] == lock.name)
entry.update(size=lock.stat().st_size, sha256=hashlib.sha256(lock.read_bytes()).hexdigest())
manifest.write_text(json.dumps(data))
PY
reject "$(reference_for)" 'sources réseau sont interdites'

# Ce bundle cohérent du point de vue de l'intégrité ne ferme plus
# les dépendances Python. pip check doit le refuser sans index.
cp -- "$work/requirements.original.yml" "$relocated/requirements.yml"
cp -- "$work/original.json" "$relocated/manifest.json"
python - "$relocated" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

bundle = Path(sys.argv[1])
manifest, lock = bundle / "manifest.json", bundle / "wheels.lock"
data = json.loads(manifest.read_text())
wheel = next(e for e in data["resources"] if e["type"] == "wheel" and e["name"] == "jinja2")
(bundle / wheel["path"]).unlink()
data["resources"].remove(wheel)
lock.write_text("".join(line for line in lock.read_text().splitlines(keepends=True)
                        if not line.startswith("jinja2==")))
entry = next(e for e in data["resources"] if e["path"] == lock.name)
entry.update(size=lock.stat().st_size, sha256=hashlib.sha256(lock.read_bytes()).hexdigest())
manifest.write_text(json.dumps(data))
PY
coherent=$(reference_for)
bash "$repo/scripts/verify-offline.sh" "$relocated" --sha256 "$coherent"
if bash "$repo/scripts/install-offline.sh" "$relocated" "$work/no-jinja" --sha256 "$coherent" \
    > "$work/transitive.log" 2>&1 || ! grep -Fi 'requires jinja2, which is not installed' "$work/transitive.log"; then
    cat "$work/transitive.log" >&2
    exit 1
fi
printf '%s\n' 'OFFLINE_VALIDATED · installation déplacée, documentation, TP, Git bare et refus attendus'
