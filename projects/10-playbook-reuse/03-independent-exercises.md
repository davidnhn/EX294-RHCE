# Exercices autonomes

## E1 · Condition calculée à l’exécution

Désactivez `p10_enable_web` sur une base propre et passez la même valeur à `tests/verify.yml`. Une inclusion omise laisse un fichier déjà déployé en place. Ajoutez une tâche d’absence si cette transition fait partie de l’énoncé.

## E2 · Comparer tags et limite

Sur une nouvelle base, appliquez `--tags web --limit web02` puis contrôlez les trois nœuds. Expliquez pourquoi `--limit infra01` ne suffit pas à lui faire exécuter le play web.

## E3 · Tâches réutilisées

Ajoutez une tâche de lecture accessible à deux plays. Comparez la description affichée avec `--list-tasks` avant et après le passage à `include_tasks`.

Recherche hors ligne. Retrouvez le champ `apply` dans `ansible-doc ansible.builtin.include_tasks` et l’ordre de chargement dans le guide des imports.
