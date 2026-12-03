# Fiche · Réutiliser des plays et des tâches

| Besoin | Commande ou mot-clé |
| --- | --- |
| Importer un play complet | `ansible.builtin.import_playbook` |
| Choisir conditionnellement des tâches | `ansible.builtin.include_tasks` |
| Voir les tâches statiques | `ansible-playbook --list-tasks` |
| Sélectionner un changement | `--tags web --limit web01` |

## Aide hors ligne et pièges

`ansible-doc ansible.builtin.import_playbook ansible.builtin.import_tasks ansible.builtin.include_tasks`, `ansible-playbook --help` et `man diff` pour comparer des journaux conservés. Une liste statique de tâches ne décrit pas le contenu chargé dynamiquement.

## Révision active

1. Où s’écrit `import_playbook` ?
2. Pourquoi `--list-tasks` ne montre-t-il pas toutes les tâches d’un include ?
3. Que fait `apply.tags` ?
4. Quelle preuve manque après `--tags web` ?
5. Où le fragment est-il lu ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
