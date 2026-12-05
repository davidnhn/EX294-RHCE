# Atelier des variables dans le parc entreprise

Démarrez dans le workspace exporté. Les exercices ci-dessous ne se connectent à aucune VM.

```bash
ansible-inventory --host web01
ansible-inventory --host web02
ansible-playbook variables.yml
ansible-playbook variables.yml -e enterprise_web_title=Recette
ansible-doc -t keyword vars
ansible-doc -t keyword vars_files
ansible-doc -t keyword gather_facts
```

| Origine | Exemple et rôle |
| --- | --- |
| [defaults/main.yml](roles/enterprise_web/defaults/main.yml) | Définit `enterprise_web_title: Portail entreprise`. Le défaut est bas dans l’ordre de priorité et permet de réutiliser le rôle. |
| [group_vars/all.yml](inventories/group_vars/all.yml) | Fournit le profil commun et `enterprise_environment: formation`. |
| [webservers](inventories/group_vars/webservers.yml) | Ajoute les paquets web et choisit `Portail régional` pour ce groupe. |
| [infrastructure](inventories/group_vars/infrastructure.yml) | Fournit les paquets serveur et le booléen `enterprise_storage_enabled: false`. |
| [host_vars](inventories/host_vars/web01.yml) | Donne le site de chaque hôte et remplace le titre seulement pour web01. |
| [vars/main.yml](roles/enterprise_accounts/vars/main.yml) | Définit les identifiants internes des comptes, dont l’usage est limité au rôle. Cette catégorie a une priorité supérieure à l’inventaire. |
| Variables d’appel | L’appel à SELinux reçoit une liste de contextes. L’appel au rôle de notice reçoit le dossier et le texte propres à l’hôte. |
| Extra-vars | `-e enterprise_web_title=Recette` supplante l’inventaire. Utilisez `-e '{"enterprise_storage_enabled":false}'` pour transmettre un booléen JSON. |
| Vault | `-e @vault.yml` fournit ici le jeton à la priorité des extra-vars. Vault protège le fichier au repos. `no_log` et `diff: false` protègent la trace de cette tâche. |
| Facts | `ansible_facts.kernel` vient du module `setup` exécuté plus tôt sur la VM et reste disponible pendant les plays suivants. |

## Expérience de diagnostic

Prédisez le titre effectif. Sur web01, `host_vars` supplante le titre du groupe. Sur web02, le titre du groupe prend le dessus sur le défaut. Une extra-var s’applique aux deux hôtes. Le type du titre est `str`. Si le titre attendu diffère, vérifiez d’abord le fichier de configuration avec `ansible --version`, puis `ansible-inventory --host web01`, recherchez la clé dans `inventories/group_vars` et `inventories/host_vars`, et rejouez [variables.yml](variables.yml) sans extra-var. Comparez inventaire et exécution dans le rôle, puisque `ansible-inventory` expose les données d’inventaire et le rôle évalue ensuite ses propres variables.

Créez un petit inventaire de diagnostic à part avec un hôte membre de `webservers` et les variables `enterprise_environment=recette enterprise_site=test` sur cet hôte. Appelez `ansible-playbook -i /chemin/inventaire.ini variables.yml`. Le titre `Portail entreprise` matérialise le dernier repli.

## Structures intermédiaires

Le rôle des paquets concatène deux listes Python avant d’appeler le module DNF. Pour `['chrony', 'tree']` et `['tree', 'httpd']`, l’expression entre parenthèses donne `['chrony', 'tree', 'tree', 'httpd']`. `unique` filtre le doublon et `list` réifie `['chrony', 'tree', 'httpd']`. Le module reçoit une liste et résout les dépendances en une seule transaction. Dans un play local, utilisez `debug: var=` sur chaque expression pour observer les valeurs et `ansible.builtin.type_debug` pour leurs types.

Le template NFS applique `sort` à `['web02', 'web01']` et obtient `['web01', 'web02']`. Pour chaque alias, `hostvars[alias]` est un dictionnaire d’hôte, dont `ansible_host` est une chaîne. Le résultat est une liste de deux clauses IP exactes dans la ligne rendue. Dans le vérificateur, `map('extract', hostvars, 'enterprise_site')` extrait une suite de chaînes dans le même ordre que les alias. Appliquez d’abord `list` pour observer `['nord', 'sud', 'siège']` si l’inventaire est dans cet ordre. `zip` associe les valeurs en paires et `dict` les convertit en `{'web01': 'nord', 'web02': 'sud', 'infra01': 'siège'}`. Le vérificateur trie ce mapping au moment de comparer le texte.

Les rapports construisent un dictionnaire dont `vcpus` et `mem_mib` sont des entiers, par exemple `{'vcpus': 2, 'mem_mib': 2048}`. `to_nice_json` sérialise ensuite ces entiers sans guillemets. Le catalogue ajoute deux listes de noms, puis les trie. Vérifiez le JSON avec `python3 -m json.tool FICHIER`. Le type `"false"` transmis comme chaîne par `-e clé=false` est une cause de faux diagnostics. Les paramètres qui pilotent le stockage exigent un booléen réel.
