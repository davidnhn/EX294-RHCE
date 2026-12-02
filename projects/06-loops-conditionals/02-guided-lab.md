# TP · Boucles, conditions et tentatives

Depuis la racine du dépôt sur le contrôleur, préparez le dictionnaire des vérifications et les groupes du laboratoire. Travaillez avec la trame dans une branche d’exercice.

1. Déclarez les contrôles `os` et `network` pour tous et `frontend` pour les serveurs web.
2. Rendez un fichier `.ready` par contrôle, utilisez `loop_var` et imprimez le nom de l’élément. Examinez le résultat `results` sur `infra01`.
3. Attendez le marqueur réseau avec `stat` et trois tentatives. Reproduisez le délai en pointant `p06_probe` vers un fichier manquant.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/06-loops-conditionals/solution/site.yml
ansible-playbook projects/06-loops-conditionals/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
