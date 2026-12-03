# TP · Fichiers et templates Jinja2

## Rendre un catalogue et préserver une ligne indépendante

Créez `work=$(mktemp -d)` et lancez `ansible-playbook -i localhost, projects/09-files-jinja2/micro-labs/playbook.yml -e "p09_micro_dir=$work"`. Lisez le catalogue et le fichier hérité. Seul `alpha` figure dans le catalogue. Le fichier hérité conserve `preserve=operator`, change `feature` et reçoit un bloc marqué. Rejouez avec le même dossier puis, dans une copie, rendez `beta` actif et prédisez quel fichier change.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez le modèle, le fichier hérité et un répertoire local pour les collectes. Travaillez avec la trame dans une branche d’exercice.

1. Créez un template qui inscrit `node` et un enregistrement par hôte web. Faites apparaître une ligne de rôle conditionnelle.
2. Initialisez un fichier de propriétés contenant `preserve=operator`, `feature=disabled` et `class=previous`. Modifiez la ligne, le bloc géré et la classe avec trois modules distincts.
3. Utilisez `stat` pour vérifier que le fichier est régulier puis `fetch` pour le copier sous `.lab/09/`. Comparez les résultats de deux hôtes.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/09-files-jinja2/solution/site.yml
ansible-playbook projects/09-files-jinja2/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
