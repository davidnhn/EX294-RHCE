#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 || ! $1 =~ ^[0-9]{2,4}$ ]]; then
    printf 'Usage · %s NUMÉRO NOUVEAU_DOSSIER\n' "$0" >&2
    exit 2
fi
exams=$(cd -- "$(dirname -- "$0")" && pwd -P)
subject="$exams/exam-$1"
target=$2
[[ -d $subject/starter && -f $subject/README.md ]] || { printf 'Sujet sans ressources candidat.\n' >&2; exit 2; }
umask 077
mkdir -- "$target"
mkdir -p -- "$target/lab/tasks" "$target/resources"
# Liste positive. La copie de séance est indépendante du dépôt du correcteur.
cp -- "$subject/README.md" "$target/"
cp -R -- "$subject/starter" "$target/"
cp -- "$exams/../lab/tasks/assert-managed.yml" "$target/lab/tasks/"
