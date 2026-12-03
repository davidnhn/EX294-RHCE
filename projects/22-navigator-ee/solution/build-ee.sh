#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."
engine=${EX294_OCI_ENGINE:-podman}
state=${EX294_EE_STATE:-.lab/22}
receipt=$state/ee-inputs.lock
if [[ ! -r $receipt ]]; then
    printf '%s\n' 'Préparez les entrées avec prepare-ee.sh ou importez les entrées approuvées et leur reçu.' >&2
    exit 2
fi
mapfile -t locked < "$receipt"
if [[ ${#locked[@]} != 2 ]] || [[ ! ${locked[0]} =~ ^registry\.access\.redhat\.com/ubi9/ubi@sha256:[0-9a-f]{64}$ ]] ||
    [[ ! ${locked[1]} =~ ^[0-9a-f]{64}$ ]]; then
    printf '%s\n' 'Reçu des entrées EE invalide.' >&2
    exit 2
fi
inputs="localhost/ex294-ee-inputs:${locked[1]}"
current=$("$engine" image inspect --format '{{.Id}}' "$inputs")
if [[ ${current#sha256:} != "${locked[1]}" ]]; then
    printf '%s\n' 'L’image locale d’entrées ne correspond pas au reçu.' >&2
    exit 1
fi

context=$(mktemp -d)
trap 'rm -rf -- "$context"' EXIT
cp -- projects/22-navigator-ee/solution/Containerfile "$context/"
case "$engine" in
    podman) pull=--pull=never ;;
    docker) pull=--pull=false ;;
    *) printf '%s\n' 'Sélectionnez le moteur podman ou docker.' >&2; exit 2 ;;
esac
image=localhost/ex294-ee:2.16.15
"$engine" build "$pull" --network none -f "$context/Containerfile" --build-arg "EE_INPUTS=$inputs" \
    --build-arg "EE_UBI=${locked[0]}" -t "$image" "$context"
"$engine" image inspect --format '{{.Id}}' "$image" > "$state/ee-image.txt"
printf '%s\n' "$image"
