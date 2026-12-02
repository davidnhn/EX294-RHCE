#!/usr/bin/env bash

# Exercice : traiter les arguments, filtrer l'état exact et imprimer chaque nom actif.
if [[ $# != 1 ]]; then
    printf 'Usage : %s FICHIER\n' "$0" >&2
    exit 2
fi

printf 'À compléter : traiter %s\n' "$1" >&2
exit 2
