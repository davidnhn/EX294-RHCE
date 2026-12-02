#!/usr/bin/env bash
set -euo pipefail

src="$1"
dest="$2"
umask 077
exec 9>"$dest/.backup.lock"
flock 9
tmp=$(mktemp "$dest/.catalog.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT

# Les options rendent identique l'archive d'un contenu inchangé.
# Le fichier temporaire partage le FS cible. mv publie donc le résultat atomiquement.
tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
    -C "$src" -cf - -- catalog.txt | gzip -n > "$tmp"
if [[ -f $dest/catalog.tar.gz ]] && cmp -s -- "$tmp" "$dest/catalog.tar.gz"; then
    printf 'UNCHANGED\n'
else
    mv -fT -- "$tmp" "$dest/catalog.tar.gz"
    printf 'UPDATED\n'
fi
