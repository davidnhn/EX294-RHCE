#!/usr/bin/env bash
set -euo pipefail

# $# est le nombre d'arguments. Le second test n'est évalué que si $1 existe.
if [[ $# != 1 || ! -r $1 || ! -f $1 ]]; then
    printf 'Usage : %s FICHIER_LISIBLE\n' "$0" >&2
    exit 2
fi

count=0
# La substitution capture la sortie de tr. Elle accepte aussi un fichier CRLF
# venant de Windows. La redirection maintient count dans le shell courant.
records=$(tr -d '\r' < "$1")
while read -r name status; do
    if [[ -n $name && $status == active ]]; then
        printf '%s\n' "$name"
        count=$((count + 1))
    fi
done <<< "$records"

printf 'count=%d\n' "$count"
