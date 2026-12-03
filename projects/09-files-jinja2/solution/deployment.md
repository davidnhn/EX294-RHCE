# Correction · Distribuer les noms de laboratoire depuis l’inventaire

La [version locale](../micro-labs/hosts.yml) et le [déploiement VM](hosts.yml) partagent le même [modèle](templates/hosts-block.j2) et la même validation. Dans le modèle, `groups.get('managed', [])` fournit par exemple `['zulu','alpha','absent']`. Le tri donne `absent`, `alpha`, `zulu`. Pour `absent`, la condition sur la chaîne vide omet la ligne. Pour `zulu`, `hostvars[host].p09_dns_name` remplace le nom dérivé. Les valeurs sont contrôlées avant le rendu et le nom de la cible est conservé dans le commentaire du bloc. `blockinfile` maintient une seule zone entre deux marqueurs.

```bash
p=projects/09-files-jinja2
work=$(mktemp -d)
ansible-playbook -i "$p/micro-labs/hosts-inventory.yml" "$p/micro-labs/hosts.yml" -e "p09_hosts_dir=$work"
cat "$work/hosts"
ansible-playbook -i "$p/micro-labs/hosts-inventory.yml" "$p/micro-labs/hosts.yml" -e "p09_hosts_dir=$work"
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/hosts.yml" "$p/tests/hosts.yml"
```

La copie contient `127.0.0.1 localhost` et les lignes `192.0.2.21 alpha.lab.ex294.test` et `192.0.2.23 stockage.lab.ex294.test`. Sur la VM, `getent -s files hosts web01.lab.ex294.test` doit renvoyer son IP privée. Après le redémarrage prévu par le laboratoire, relancez `tests/hosts.yml` et vérifiez les mêmes lignes.

[Revenir à l’énoncé](../07-deployment.md)
