# TP · Variables, facts et résultats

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
