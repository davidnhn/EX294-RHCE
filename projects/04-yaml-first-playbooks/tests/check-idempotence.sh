#!/usr/bin/env bash
set -euo pipefail

project=projects/04-yaml-first-playbooks
deployment=${1:-"$project/solution/site.yml"}
if (( $# > 0 )); then shift; fi

# Garder le point d'entrée de l'exercice et réutiliser le contrôle transversal.
exec bash scripts/check-convergence.sh "$deployment" "$project/tests/verify.yml" "$@"
