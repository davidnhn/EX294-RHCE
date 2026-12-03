# Correction · Construire deux ateliers transversaux depuis un répertoire vide

Les [corrections web](web-atelier.yml) et [réseau](network-atelier.yml) composent des sous-systèmes complets. Le [contrôle web](../tests/web-atelier.yml) et le [contrôle réseau](../tests/network-atelier.yml) reprennent les lectures d’état. Les deux ateliers sont indépendants. Les imports résolvent des chemins de playbooks côté contrôleur.

Voici une préparation reproductible du répertoire vierge avec le contrat d’inventaire de `03-ready`. Dans une tentative autonome, écrivez les mêmes fichiers avant d’ouvrir les corrections.

```bash
repo=$PWD
work=$(mktemp -d)
cp -R "$repo/inventories/lab/." "$work/"
mv "$work/hosts.yml" "$work/inventory.yml"
cat > "$work/ansible.cfg" <<'EOF'
[defaults]
inventory = inventory.yml
host_key_checking = True
retry_files_enabled = False
EOF
atelier=web
for target in solution tests; do
    sed 's@ansible.builtin.import_playbook: ../../\(.*\)@ansible.builtin.import_playbook: "{{ atelier_repo }}/projects/\1"@' \
        "$repo/projects/24-enterprise-infrastructure/$target/$atelier-atelier.yml" > "$work/$target.yml"
done
ANSIBLE_CONFIG="$work/ansible.cfg" ansible-inventory --graph
```

Pour le web, préparez l’[entrée signée](../../11-packages-repositories/solution/deployment.md) et le [Vault comptes](../../12-users-groups/solution/deployment.md) avant les commandes, comme dans leurs TP. Créez `$work/vars.yml` avec la valeur suivante.

```yaml
---
p13_server_name: "{{ 'editeur.ex294.test' if inventory_hostname == 'web01' else 'archives.ex294.test' }}"
```

```bash
read -r -p 'Empreinte approuvée : ' fingerprint
read -r -p 'VERSION-RELEASE de tree : ' tree_version
args=(-i "$work/inventory.yml" -e "atelier_repo=$repo" -e "@$work/vars.yml")
args+=(-e "p11_key_fingerprint=$fingerprint" -e "p11_deploy_tree_version=$tree_version" --vault-id users@prompt)
bash "$repo/scripts/check-convergence.sh" --expect-hosts web01,web02,infra01 "$work/solution.yml" "$work/tests.yml" "${args[@]}"
```

Pour l’atelier réseau, refaites la préparation avec `atelier=network` et utilisez les entrées suivantes. Passez uniquement le premier tableau `args` du bloc ci-dessus, sans les paramètres RPM/Vault.

```yaml
---
p18_hostname: "{{ inventory_hostname }}.atelier.ex294.test"
p18_swappiness: "{{ 15 if 'webservers' in group_names else 35 }}"
p14_firewall_state: "{{ 'enabled' if inventory_hostname == 'web01' else 'disabled' }}"
p16_nfs_name: partage-atelier.ex294.test
```

Après le reboot d’exercice, jouez `ansible-playbook "$work/tests.yml"` avec le tableau de paramètres de l’atelier. L’atelier web lit les réponses nommées après le boot. L’atelier réseau confirme le refus sur le trajet privé en plus de la lecture locale et du catalogue NFS. Restaurez le snapshot convenu pour l’autre atelier.

[Revenir à l’énoncé](../07-deployment.md)
