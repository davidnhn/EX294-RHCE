#!/usr/bin/env bash

# Exercice : identifier la correspondance trop large et le compteur perdu.
count=0
grep active "${1:?Indiquez le fichier services.txt}" |
    while read -r name status; do
        printf '%s\n' "$name"
        count=$((count + 1))
    done
printf 'count=%d\n' "$count"
