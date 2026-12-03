# TP · Variables, facts et résultats

## Suivre la source d’une condition inattendue

Prédisez le statut des tâches « Tester la valeur brute » et « Tester la valeur convertie » pour les trois exécutions ci-dessous. Dans le passage JSON ajoutez `"p05_scope_value":"reserve"`. Comparez les affichages avant et après `set_fact` à la valeur d’inventaire. Retirez l’extra-var et localisez la tâche qui fait changer la valeur.

## Micro-TP local · Retrouver la provenance de chaque champ

Le [playbook](micro-labs/playbook.yml) et son [inventaire](micro-labs/inventory.yml) utilisent un alias en connexion locale. Les commandes lisent le noyau et aucun rapport persistant n’est écrit. Depuis la racine avec le venv actif, définissez `ANSIBLE_CONFIG="$PWD/ansible.cfg"` si vous travaillez sous WSL.

1. Comparez `ansible-inventory` avec la sortie de `debug`. Prédisez le `tier` vu dans chacun et le type de `enabled`.

   ```bash
   p=projects/05-variables-facts/micro-labs
   ansible-inventory -i "$p/inventory.yml" --host report01
   ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" --limit report01
   ```

2. Retrouvez `p05_micro_version` dans `vars` et lisez dans quel ordre s’exécutent `command` puis `set_fact`. Dans les sorties, comparez `stdout` à l’unique élément de `stdout_lines` et relevez `rc: 0` et `changed: false`.
3. Vérifiez l’effet de la syntaxe clé-valeur, puis du JSON. Dans les deux cas, `tier` vaut `reserve`. Cherchez d’abord `enabled_type` et expliquez son changement entre les deux exécutions.

   ```bash
   ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" --limit report01 \
     -e 'p05_tier=reserve p05_micro_enabled=false'
   ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" --limit report01 \
     -e '{"p05_tier":"reserve","p05_micro_enabled":false}'
   ```

4. Suivez `aliases`, `selected` puis `web_team`. Le récapitulatif ne contient que `report01`, et le rapport cite `plateforme` depuis `reference01`. L’assertion finale compare le noyau à `setup`, l’équipe à l’inventaire et le dictionnaire au JSON redécodé.

Faites l’[exercice A](03-independent-exercises.md) pour gérer un champ d’inventaire absent. Le TP suivant reprend les mêmes idées avec le snapshot `03-ready`.

## TP sur VM · Construire et vérifier un rapport persistant

Depuis la racine du dépôt sur le contrôleur, préparez une liste de services et l’inventaire de 02. Travaillez avec la trame dans une branche d’exercice.

1. Affichez `ansible-inventory --host web02`, puis relevez le type de `web_team`.
2. Avec `setup`, relevez la famille et la version du système. Lancez `uname -r` avec `command` et explorez `kernel.stdout`, `kernel.rc` et `kernel.stdout_lines`.
3. Définissez une liste dans un fichier de variables. Chargez les libellés sous une clé distincte pour éviter une collision. Construisez le dictionnaire puis sérialisez-le en JSON.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/05-variables-facts/solution/site.yml
ansible-playbook projects/05-variables-facts/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
