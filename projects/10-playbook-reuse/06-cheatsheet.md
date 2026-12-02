# Fiche · Réutiliser des plays et des tâches

| Besoin | Commande ou mot-clé |
| --- | --- |
| Importer un play complet | `ansible.builtin.import_playbook` |
| Choisir conditionnellement des tâches | `ansible.builtin.include_tasks` |
| Voir les tâches statiques | `ansible-playbook --list-tasks` |
| Sélectionner un changement | `--tags web --limit web01` |
