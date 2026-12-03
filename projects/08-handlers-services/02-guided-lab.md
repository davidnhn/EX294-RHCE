# TP · Handlers et services

## Provoquer deux notifications puis rejouer

Créez un dossier avec `work=$(mktemp -d)`. Exécutez deux fois `ansible-playbook -i localhost, projects/08-handlers-services/micro-labs/playbook.yml -e "p08_micro_dir=$work"`. Prédisez le nombre de lignes `RUNNING HANDLER`. Lisez `"$work/applied.txt"`, puis relancez avec `-e p08_micro_header=maintenance`. Attendez un seul traitement pour la transition et `maintenance` dans le fichier.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez Apache et une page qui retourne HTTP 200. Travaillez avec la trame dans une branche d’exercice.

1. Depuis web01, vérifiez `httpd -M` et la présence de `headers_module`. Relevez les en-têtes existants avec `curl -I`.
2. Préparez une directive Header dans un fichier de surcharge. Testez le candidat avant le remplacement et liez le changement à un sujet de notification.
3. Lisez l’en-tête après `flush_handlers`. Rejouez avec `-e p08_header=maintenance` et réalisez la validation avec la même valeur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/08-handlers-services/solution/site.yml
ansible-playbook projects/08-handlers-services/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
