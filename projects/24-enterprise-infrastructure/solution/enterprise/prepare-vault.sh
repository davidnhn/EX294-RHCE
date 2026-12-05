#!/usr/bin/env bash
# Générer l’entrée chiffrée hors du workspace, sans fichier secret en clair.
set -euo pipefail

if [[ $# != 2 || -e $1 || -L $1 ]]; then
    printf 'Usage · bash prepare-vault.sh NOUVEAU_FICHIER_VAULT ID@SOURCE\n' >&2
    exit 2
fi
umask 077
work=$(mktemp -d -- "$(dirname -- "$1")/.ex294-vault.XXXXXXXX")
trap 'rm -f -- "$work/vault.yml"; rmdir -- "$work"' EXIT
python3 -c 'import secrets; print("enterprise_vault_token:", secrets.token_hex(32))' |
    ansible-vault encrypt --vault-id "$2" --output "$work/vault.yml" -
chmod 0600 "$work/vault.yml"
# Un lien atomique échoue si un fichier du même nom est apparu entre-temps.
ln -- "$work/vault.yml" "$1"
