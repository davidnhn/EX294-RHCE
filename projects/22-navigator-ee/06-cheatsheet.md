# Fiche · Navigator et Execution Environments

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les paramètres | `ansible-navigator settings --effective` |
| Consulter un module dans l’image | `ansible-navigator doc -m stdout FQCN` |
| Lister le contenu | `ansible-navigator collections -m stdout` |
| Prouver l’identité d’image | `podman image inspect` |

## Aide hors ligne et pièges

`ansible-navigator --help`, `ansible-navigator settings --help`, `ansible-navigator doc ansible.builtin.copy -m stdout` et `man podman-inspect` sur l’hôte outillé. Vérifiez le runtime avant d’ajouter une dépendance.

## Révision active

1. Quel Python utilise Core dans une exécution native ?
2. Où tourne la tâche pour localhost en EE ?
3. Comment rechercher le module dans le bon environnement ?
4. Pourquoi garder un digest en plus du tag ?
5. Pourquoi un run natif réussi ne suffit-il pas pour le volet SSH en EE ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
