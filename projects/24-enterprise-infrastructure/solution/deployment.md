# Correction · Construire deux ateliers transversaux depuis un répertoire vide

Les [corrections web](web-atelier.yml) et [réseau](network-atelier.yml) composent des sous-systèmes complets. Le [contrôle web](../tests/web-atelier.yml) et le [contrôle réseau](../tests/network-atelier.yml) reprennent les lectures d’état. Les deux ateliers sont indépendants. Les imports résolvent des chemins de playbooks côté contrôleur.

Le [générateur de correction](prepare-atelier.sh) prépare un répertoire distinct par appel avec l’inventaire et ses variables, les deux points d’entrée et son propre `ansible.cfg`. Dans une tentative autonome, écrivez les mêmes fichiers avant d’ouvrir le générateur. L’option `inventory = inventory.yml` désigne un fichier relatif à cette configuration et `host_key_checking = True` conserve la vérification SSH.

```bash
repo=$PWD
work=$(bash projects/24-enterprise-infrastructure/solution/prepare-atelier.sh web)
export ANSIBLE_CONFIG="$work/ansible.cfg"
ansible --version
ansible-config dump --only-changed
ansible-inventory --graph
```

Pour le web, préparez l’[entrée signée](../../11-packages-repositories/solution/deployment.md) et le [Vault comptes](../../12-users-groups/solution/deployment.md) avant les commandes, comme dans leurs TP. Créez `$work/vars.yml` avec la valeur suivante.

```yaml
---
p13_server_name: "{{ 'editeur.ex294.test' if inventory_hostname == 'web01' else 'archives.ex294.test' }}"
```

```bash
read -r -p 'Empreinte approuvée : ' fingerprint
read -r -p 'VERSION-RELEASE de tree : ' tree_version
args=(-e "atelier_repo=$repo" -e "@$work/vars.yml")
args+=(-e "p11_key_fingerprint=$fingerprint" -e "p11_deploy_tree_version=$tree_version" --vault-id users@prompt)
bash "$repo/scripts/check-convergence.sh" --expect-hosts web01,web02,infra01 "$work/solution.yml" "$work/tests.yml" "${args[@]}"
```

Pour l’atelier réseau, appelez le générateur avec `network` dans une nouvelle variable `work` et exportez son propre `ANSIBLE_CONFIG="$work/ansible.cfg"`. Vérifiez le nouveau chemin avec `ansible --version` et l’origine de `DEFAULT_HOST_LIST` avec `ansible-config dump --only-changed`. Utilisez les entrées suivantes dans son `vars.yml` et redéfinissez `args=(-e "atelier_repo=$repo" -e "@$work/vars.yml")`. Relancez la convergence avec cette configuration.

```yaml
---
p18_hostname: "{{ inventory_hostname }}.atelier.ex294.test"
p18_swappiness: "{{ 15 if 'webservers' in group_names else 35 }}"
p14_firewall_state: "{{ 'enabled' if inventory_hostname == 'web01' else 'disabled' }}"
p16_nfs_name: partage-atelier.ex294.test
```

Après le reboot d’exercice, exécutez `ansible-playbook "$work/tests.yml" "${args[@]}"` dans le shell où `ANSIBLE_CONFIG` pointe toujours vers cet atelier. Le chemin doit apparaître dans `ansible --version` avant le déploiement, la convergence et la vérification. L’atelier web lit les réponses nommées après le boot. L’atelier réseau confirme le refus sur le trajet privé en plus de la lecture locale et du catalogue NFS. Restaurez le snapshot convenu pour l’autre atelier.

[Revenir à l’énoncé](../07-deployment.md)
