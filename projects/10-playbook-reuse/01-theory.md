# Réutiliser des plays et des tâches

**Prérequis** — structure d’un play, conditions et inventaire des projets 04 à 06.

**Objectifs** — prédire les tâches découvertes avant exécution puis isoler un fragment avec tags et condition.

- **HIGH** — découpage playbook/tâches et réutilisation statique ou dynamique.
- **MEDIUM** — tags, visibilité et portée des conditions.
- **LOW** — choix du fragment selon une donnée d’exécution.

## Suivre le moment où un fichier est chargé

`import_playbook` insère une liste de plays au niveau racine. `import_tasks` insère une liste de tâches sous `tasks` au chargement du play. Ces tâches sont visibles dans `--list-tasks`. `include_tasks` est une tâche qui charge son fragment pendant l’exécution. Une expression `when` sur cette tâche décide si elle entre dans le fragment. À l’inverse, une condition sur un import est portée par les tâches importées et peut être réévaluée par tâche.

Dans le [micro-TP](micro-labs/playbook.yml), le fragment est identique et reçoit tantôt `statique`, tantôt `dynamique`. `tags: variante` sur l’inclusion sélectionne la tâche qui charge le fichier. `apply: {tags: variante}` applique le même tag aux tâches chargées. Le fichier est lu sur le contrôleur et ses modules visent les hôtes du play. Dans le scénario distant, le garde de laboratoire est importé avec `tags: always`. Une sélection partielle du scénario doit conserver ce garde et un rejeu complet doit finir par la validation indépendante.

`import_playbook` se place au niveau racine de la liste de plays. `import_tasks` déplie une liste de tâches pendant l’analyse. `include_tasks` choisit pendant l’exécution et peut utiliser un résultat calculé sur l’hôte. Un tag posé sur un import est propagé. Sur un include, taguez l’include et ses tâches avec `apply` lorsque c’est l’intention. `--limit` filtre les hôtes à l’intérieur des groupes déjà choisis.

Une inclusion inconnue au moment de l’analyse n’apparaît pas intégralement dans `--list-tasks`. Le TP conserve le contrôle d’identité dans les pré-tâches avec le tag `always`. Gardez ce tag lors d’une exécution sélective.

[Réutilisation dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_reuse.html)
