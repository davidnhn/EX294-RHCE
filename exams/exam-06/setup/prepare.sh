#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 2 || ! -f $2 || $(basename -- "$2") != labops-training-1.0.0.tar.gz ]]; then
    printf 'Usage · %s NOUVEAU_DOSSIER ARCHIVE_LABOPS_VERIFIEE\n' "$0" >&2
    exit 2
fi
subject=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
target=$1
umask 077
mkdir -- "$target"
target=$(realpath -- "$target")
bash "$subject/../prepare-candidate.sh" 06 "$target/consignes"
install -m 0644 -- "$2" "$target/consignes/resources/"
export GIT_ALLOW_PROTOCOL=file GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
git init --bare --initial-branch=main "$target/origin.git"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
git init --initial-branch=main "$work"
cp -R -- "$target/consignes/starter" "$target/consignes/lab" "$work/"
cat > "$work/.gitignore" <<'EOF'
/resources/
/collections/
/.lab/
/.ansible/
*-artifact-*.json
ansible-navigator.log
EOF
git -C "$work" add -- starter lab .gitignore
git -C "$work" -c user.name='Opérateur EX294' -c user.email=ex294@example.invalid \
    commit -m 'Préparer les données Aurore'
git -C "$work" push "$target/origin.git" main
