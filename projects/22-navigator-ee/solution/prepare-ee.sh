#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."
engine=${EX294_OCI_ENGINE:-podman}
source_dir=projects/22-navigator-ee/solution
base=${1:-$(< "$source_dir/ubi9.ref")}
if [[ ! $base =~ ^registry\.access\.redhat\.com/ubi9/ubi(:[a-zA-Z0-9._-]+|@sha256:[0-9a-f]{64})$ ]]; then
    printf '%s\n' 'Indiquez une référence UBI 9 approuvée avec son tag explicite ou son digest.' >&2
    exit 2
fi

"$engine" pull "$base"
if [[ $base == *@sha256:* ]]; then
    base_ref=$base
else
    digests=$("$engine" image inspect --format '{{range .RepoDigests}}{{println .}}{{end}}' "$base")
    base_ref=$(sed -n '/^registry\.access\.redhat\.com\/ubi9\/ubi@sha256:[0-9a-f]\{64\}$/p' <<< "$digests" | head -n 1)
fi
[[ $base_ref =~ @sha256:[0-9a-f]{64}$ ]]

context=$(mktemp -d)
trap 'rm -rf -- "$context"' EXIT
cp -- "$source_dir/Containerfile.inputs" requirements{,-dev,-navigator}.txt requirements.yml "$context/"
build_opts=()
if [[ -n ${EX294_PREPARE_NETWORK:-} ]]; then
    build_opts+=(--network "$EX294_PREPARE_NETWORK")
fi
candidate=localhost/ex294-ee-candidate:${context##*/}
"$engine" build "${build_opts[@]}" -f "$context/Containerfile.inputs" \
    --build-arg "EE_BASE=$base_ref" -t "$candidate" "$context"
image_id=$("$engine" image inspect --format '{{.Id}}' "$candidate")
digest=${image_id#sha256:}
[[ $digest =~ ^[0-9a-f]{64}$ ]]
inputs="localhost/ex294-ee-inputs:$digest"

# Les relevés décrivent la fermeture de dépendances réellement résolue.
"$engine" run --rm --network none --user ex294 "$candidate" bash -ec '
    python --version
    ansible --version
    ansible-navigator --version
    ansible-lint --version
    git --version
    ansible-galaxy collection list
    rpm -qa | LC_ALL=C sort
    python -m pip freeze --all
' > "$context/runtime-versions.txt"
"$engine" tag "$candidate" "$inputs"
install -d -m 0700 .lab/22
install -m 0600 "$context/runtime-versions.txt" .lab/22/runtime-versions.txt
printf '%s\n%s\n' "$base_ref" "$digest" > "$context/ee-inputs.lock"
install -m 0600 "$context/ee-inputs.lock" .lab/22/ee-inputs.lock
printf 'UBI %s\nEntrées %s\n' "$base_ref" "$inputs"
