#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
engine=${EX294_OCI_ENGINE:-podman}
image=${EX294_EE_IMAGE:-localhost/ex294-ee:2.16.15}
expected=${EX294_EE_ID:-}
state=${EX294_EE_STATE:-"$repo/.lab/22"}

if [[ -z $expected && $image == localhost/ex294-ee:2.16.15 && -r $state/ee-image.txt ]]; then
    expected=$(<"$state/ee-image.txt")
fi
if [[ $engine != podman && $engine != docker ]] || [[ ! ${expected#sha256:} =~ ^[0-9a-f]{64}$ ]]; then
    printf '%s\n' 'Vérifiez le moteur et le reçu ee-image.txt, ou indiquez EX294_EE_ID depuis une source approuvée.' >&2
    exit 2
fi
if ! actual=$("$engine" image inspect --format '{{.Id}}' "$image") ||
    [[ ${actual#sha256:} != "${expected#sha256:}" ]]; then
    printf 'Image EE absente ou identifiant inattendu pour %s (attendu %s, obtenu %s).\n' \
        "$image" "$expected" "${actual:-absent}" >&2
    exit 1
fi
