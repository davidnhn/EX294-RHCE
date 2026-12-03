# TP · Rôles réutilisables

## Isoler le rôle local et jouer une variante

Préparez `work=$(mktemp -d)` puis lancez `ansible-playbook -i localhost, projects/19-custom-roles/micro-labs/playbook.yml -e "p19_micro_dir=$work"`. Lisez `"$work/catalog.json"` avec `python3 -m json.tool`. Rejouez avec `-e p19_micro_profile=campus`, puis avec les mêmes arguments. Comparez le profil, le schéma et le dernier `changed`.

## Rôle complet sur les VM

Depuis la racine du dépôt sur le contrôleur, préparez les paramètres des groupes et l’arborescence d’un rôle. Travaillez avec la trame dans une branche d’exercice.

1. Créez un rôle local de catalogue avec `ansible-galaxy role init`. Définissez un environnement et une liste par défaut, puis une version de schéma sous vars.
2. Extrayez la préparation du répertoire dans une dépendance. Utilisez un template JSON et validez le candidat avant notification.
3. Invoquez le même rôle depuis un seul play. Donnez au groupe web un service supplémentaire via les paramètres et comparez les fichiers générés.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/19-custom-roles/solution/site.yml
ansible-playbook projects/19-custom-roles/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
