#!/usr/bin/env bash
# Le répertoire d’archives est issu d’un bundle vérifié ou de l’opérateur.
set -euo pipefail

if [[ $# != 2 ]]; then
    printf 'Usage · bash install-content.sh DOSSIER_COLLECTIONS ARCHIVE_ROLE\n' >&2
    exit 2
fi
collections=$(realpath -e -- "$1")
role=$(realpath -e -- "$2")
cd -- "$(dirname -- "$0")"
# Les contenus installés sont des sources publiques lues par l’utilisateur de l’EE.
install -d -m 0755 .local .local/{collections,roles}
install -d -m 0700 .local/archives
install -m 0600 -- "$role" .local/archives/ex294_local_notice.tar.gz
# Les chemins complets passent comme arguments distincts, même s’ils ont des espaces.
ansible-galaxy collection install --offline --no-deps -p .local/collections \
    "$collections/ansible-posix-1.6.2.tar.gz" "$collections/community-general-10.7.0.tar.gz"
ansible-galaxy role install --no-deps -p .local/roles -r requirements.yml
