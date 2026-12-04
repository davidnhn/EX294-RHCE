#!/usr/bin/env bash
set -euo pipefail

[[ $# == 1 && -r $1 && -f $1 ]] || exit 2
IFS= read -r line < "$1" || exit 3
[[ $line == reprise=sillage-8 ]] || exit 3
printf '%s\n' 'reçu courant'
