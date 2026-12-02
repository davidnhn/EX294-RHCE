#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."
base_image=registry.access.redhat.com/ubi9/ubi:latest
podman pull "$base_image"
base_ref=$(podman image inspect --format '{{ index .RepoDigests 0 }}' "$base_image")
[[ $base_ref == *@sha256:* ]]

# Limiter le contexte au Containerfile et aux manifestes de dépendances.
build_dir=$(mktemp -d)
trap 'rm -f -- "$build_dir/Containerfile" "$build_dir/requirements.txt" "$build_dir/requirements.yml"; rmdir -- "$build_dir"' EXIT
cp projects/22-navigator-ee/solution/Containerfile requirements.txt requirements.yml "$build_dir/"
podman build --build-arg "EE_BASE=$base_ref" -t localhost/ex294-ee:2.16.15 "$build_dir"
install -d -m 0700 .lab/22
printf '%s\n' "$base_ref" > .lab/22/base-image.txt
podman image inspect --format '{{ .Id }}' localhost/ex294-ee:2.16.15 > .lab/22/ee-image.txt
