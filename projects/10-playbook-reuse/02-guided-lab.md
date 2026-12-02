# TP · Réutiliser des plays et des tâches

Depuis la racine du dépôt sur le contrôleur, préparez deux plays et une liste de tâches pour chacun. Travaillez avec la trame dans une branche d’exercice.

1. Placez un play `common` et un play `web` sous `plays/`. Importez-les depuis un point d’entrée.
2. Importez la tâche du marqueur commun et incluez les tâches web sous condition. Comparez `--list-tasks` et le journal réel.
3. Sur une base propre, exécutez `--tags common`, puis `--tags web --limit web01`. Prouvez que seul web01 porte la variante. Terminez par une exécution complète et le contrôle.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/10-playbook-reuse/solution/site.yml
ansible-playbook projects/10-playbook-reuse/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
