# Corrections des exercices du projet 05

Revenez aux [énoncés](../03-independent-exercises.md) pour comparer les preuves. Utilisez l’inventaire du micro-TP pour A et les VM préparées pour E1 à E3.

## A · Préserver le rapport quand une clé manque

Dans le dictionnaire du micro-TP, adaptez la valeur de `web_team`.

```yaml
web_team: "{{ hostvars[p05_micro_ref]['web_team'] | default('non renseignée') }}"
```

Dans l’assertion finale, remplacez la comparaison existante sur l’équipe par `p05_micro_report.web_team == p05_micro_expected_team`. Depuis la racine, préparez `p=projects/05-variables-facts/micro-labs` et lancez une première exécution avec `-e 'p05_micro_expected_team=plateforme'`. Ensuite, retirez `web_team` de l’inventaire local tout en conservant l’hôte sous la forme `reference01: {}`. Vérifiez son inventaire avec `ansible-inventory -i "$p/inventory.yml" --host reference01`. Rejouez avec l’attendu explicite suivant.

```bash
p=projects/05-variables-facts/micro-labs
ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" --limit report01 \
  -e '{"p05_micro_expected_team":"non renseignée"}'
```

Le rapport change sur le seul champ `web_team`. Les contrôles de noyau et de relecture JSON restent satisfaits. La valeur de repli couvre une propriété manquante. Pour un groupe qui pourrait être vide, traitez l’absence d’alias avant l’accès `[0]`.

## E1 · Relever la valeur d’inventaire puis celle du play

Déclarez `p05_tier: infrastructure-standard` dans `inventories/lab/group_vars/managed.yml`. Affichez `p05_tier` et `p05_micro_enabled | type_debug` dans une tâche de diagnostic sous `tasks` après le garde. Pour essayer les deux formes dans votre play sur VM, définissez d’abord `p05_micro_enabled: false` sous `vars` et conservez le même play pour les deux appels.

```bash
p=projects/05-variables-facts
ansible-inventory --host web02
ansible-playbook "$p/solution/site.yml" --limit web02 -e 'p05_micro_enabled=false'
ansible-playbook "$p/solution/site.yml" --limit web02 \
  -e '{"p05_micro_enabled":false,"p05_tier":"reserve"}'
ansible-playbook "$p/tests/verify.yml" --limit web02 -e p05_tier=reserve
```

L’inventaire montre `infrastructure-standard`. Le premier play utilise `standard` et affiche `str`. Le second utilise `reserve` et affiche `bool`. Dans une session sur `web02`, lisez aussi `/var/tmp/ex294-05.json` et trouvez `"tier": "reserve"`. Rejouez sans extra-var pour restaurer le rapport par défaut.

## E2 · Comparer le rapport à une nouvelle observation

Ajoutez `major: "{{ ansible_facts.distribution_major_version }}"` sous `p05_report`. Dans une copie de travail du vérificateur, ajoutez `p05_parsed.major == ansible_facts.distribution_major_version` aux assertions. La version majeure attendue sur les VM est la chaîne `'10'`. Le test existant compare déjà `p05_parsed.kernel` avec le `stdout` de sa propre exécution de `uname -r`.

Depuis la console d’une cible, comparez aussi `uname -r` à la valeur de `kernel` dans le fichier. La tâche de lecture présente `ok` grâce à `changed_when: false` et le vérificateur doit finir avec `changed=0`. Avec les mêmes données, rejouez le déploiement et vérifiez que la tâche de copie affiche `ok` et que le récapitulatif indique `changed=0`.

## E3 · Expliquer une donnée issue d’un hôte hors sélection

Après le garde, affichez `group_names` pour l’hôte courant, puis `groups['webservers']` et `groups['webservers'][0]`. La solution calcule déjà `web_team` avec cet alias. Exécutez la solution et le vérificateur sous `--limit infra01`. Avec l’inventaire fourni, le premier serveur web est `web01`. Comparez `ansible-inventory --host web01` au champ `web_team` du fichier sur `infra01`. Seul `infra01` apparaît dans le récapitulatif. La donnée utilisée est lue dans l’inventaire du contrôleur.
