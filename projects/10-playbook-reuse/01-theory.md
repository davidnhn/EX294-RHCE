# Réutiliser des plays et des tâches

`import_playbook` se place au niveau racine de la liste de plays. `import_tasks` déplie une liste de tâches pendant l’analyse. `include_tasks` choisit pendant l’exécution et peut utiliser un résultat calculé sur l’hôte. Un tag posé sur un import est propagé. Sur un include, taguez l’include et ses tâches avec `apply` lorsque c’est l’intention. `--limit` filtre les hôtes à l’intérieur des groupes déjà choisis.

Une inclusion inconnue au moment de l’analyse n’apparaît pas intégralement dans `--list-tasks`. Le TP conserve le contrôle d’identité dans les pré-tâches avec le tag `always`. Gardez ce tag lors d’une exécution sélective.

[Réutilisation dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_reuse.html)
