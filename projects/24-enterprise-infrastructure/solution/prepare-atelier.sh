#!/usr/bin/env bash
set -euo pipefail

case "${1:-}" in
    web|network) atelier=$1 ;;
    *) printf 'Usage · %s web|network\n' "$0" >&2; exit 2 ;;
esac
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
work=$(mktemp -d)
install -m 0600 "$repo/inventories/lab/hosts.yml" "$work/inventory.yml"
cp -R "$repo/inventories/lab/group_vars" "$repo/inventories/lab/host_vars" "$work/"
cat > "$work/ansible.cfg" <<'EOF'
[defaults]
inventory = inventory.yml
host_key_checking = True
retry_files_enabled = False
EOF
for target in solution tests; do
    sed 's@ansible.builtin.import_playbook: ../../\(.*\)@ansible.builtin.import_playbook: "{{ atelier_repo }}/projects/\1"@' \
        "$repo/projects/24-enterprise-infrastructure/$target/$atelier-atelier.yml" > "$work/$target.yml"
done
printf '%s\n' "$work"
