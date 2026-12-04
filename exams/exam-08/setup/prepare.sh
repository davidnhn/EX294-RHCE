#!/usr/bin/env bash
set -euo pipefail
if [[ $# != 1 ]]; then
    printf 'Usage · %s NOUVEAU_DOSSIER\n' "$0" >&2
    exit 2
fi
exam=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
bash "$exam/../prepare-candidate.sh" 08 "$1"
tar -C "$exam/setup/content" -czf "$1/resources/sillage-receipt-1.0.0.tar.gz" sillage_receipt
