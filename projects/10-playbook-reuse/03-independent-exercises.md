# Exercices autonomes

## S · Construire un point d’entrée et deux modes de chargement

Depuis trois fichiers vides, créez un point d’entrée, un play local et un fragment de tâches. Faites afficher `socle` sans variante, puis uniquement `option` avec un tag et un booléen vrai. Avec le même tag et le booléen faux, le fragment optionnel doit être écarté. Prouvez les différences via la liste de tâches et le journal.

1. Déterminez le type YAML de chaque fichier et le moment où il doit être lu.
2. Le tag de la tâche qui charge dynamiquement un fichier doit aussi atteindre les tâches qu’elle charge.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Condition calculée à l’exécution

Désactivez `p10_enable_web` sur une base propre et passez la même valeur à `tests/verify.yml`. Une inclusion omise laisse un fichier déjà déployé en place. Ajoutez une tâche d’absence si cette transition fait partie de l’énoncé.

## E2 · Comparer tags et limite

Sur une nouvelle base, appliquez `--tags web --limit web02` puis contrôlez les trois nœuds. Expliquez pourquoi `--limit infra01` ne suffit pas à lui faire exécuter le play web.

## E3 · Tâches réutilisées

Ajoutez une tâche de lecture accessible à deux plays. Comparez la description affichée avec `--list-tasks` avant et après le passage à `include_tasks`.

Recherche hors ligne. Retrouvez le champ `apply` dans `ansible-doc ansible.builtin.include_tasks` et l’ordre de chargement dans le guide des imports.
