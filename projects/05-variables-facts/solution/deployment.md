# Correction · Inventorier des machines de tailles différentes

Depuis la racine, appliquez le [play matériel](hardware.yml) puis le [vérificateur](../tests/hardware.yml).

```bash
p=projects/05-variables-facts
ansible-playbook -i localhost, "$p/micro-labs/hardware.yml"
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/hardware.yml" "$p/tests/hardware.yml"
```

Le play local couvre trois topologies simulées sans lire, monter ou modifier un disque. Dans `ansible_facts.devices`, la clé `sda` identifie la donnée `{size: '40.00 GB'}`. `dict2items` l’expose sous `{key: sda, value: {size: '40.00 GB'}}`. Le tri s’applique à `key`, puis la tâche garde `name: sda` et `size: '40.00 GB'`. Le dictionnaire final est composé en une expression pour conserver les nombres et `null`. Le contrôleur sérialise le rapport. `copy` contrôle les octets et les attributs sur la VM. Pour diagnostiquer une divergence, comparez le JSON à `lsblk -d -o NAME,SIZE` et aux facts du nœud. Les tailles issues de `setup` restent en texte avec leur unité, sans conversion implicite.

[Revenir à l’énoncé](../07-deployment.md)
