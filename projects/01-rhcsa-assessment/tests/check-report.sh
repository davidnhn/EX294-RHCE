#!/usr/bin/env bash
set -euo pipefail

report=${1:?Indiquez le script à évaluer}
fixture=${2:?Indiquez le fichier services.txt}
output=$(bash "$report" "$fixture")
if [[ $output != $'sshd\ncount=1' ]]; then
    printf 'Sortie inattendue du rapport :\n%s\n' "$output" >&2
    exit 1
fi
if bash "$report" >/dev/null 2>&1; then
    printf 'Le script doit rejeter un appel sans argument.\n' >&2
    exit 1
else
    [[ $? == 2 ]]
fi
