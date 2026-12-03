# Rôles réutilisables

**Prérequis** — projets 08 à 10, variables, modèles et réutilisation.

**Objectifs** — construire un rôle local paramétrable, expliquer sa résolution et prouver le document rendu sur deux variantes.

- **HIGH** — arborescence et paramètres du rôle.
- **MEDIUM** — dépendances, handlers et validation d’un template.
- **LOW** — choix entre `import_role` et `include_role`.

## Lire l’arborescence comme le contrat d’un rôle

| Dossier | Ce qu’Ansible y cherche |
| --- | --- |
| `defaults/main.yml` | Valeurs faciles à surcharger, comme le profil ou la liste de services |
| `vars/main.yml` | Valeurs de rôle plus prioritaires que les defaults, comme la version de schéma |
| `tasks/main.yml` | Tâches à appliquer à la cible |
| `handlers/main.yml` | Actions différées référencées par les notifications |
| `templates/` et `files/` | Fichiers `.j2` à rendre et fichiers source à copier depuis le contrôleur |
| `meta/main.yml` | Dépendances et métadonnées. Le rôle de base prépare le répertoire avant le rendu |

Le [micro-TP](micro-labs/playbook.yml) utilise `include_role` comme tâche. Le rôle est chargé à l’exécution. `import_role` insère ses tâches statiquement, comme dans la solution du parc. Dans cette solution, `p19_services` est la liste `['sshd', 'chronyd']`. La condition ajoute `['httpd']` sur les nœuds web et `[]` sur les autres. `+` concatène les listes. Le template sérialise la liste en JSON et `python3 -m json.tool` valide le candidat sur la cible. Un changement de paramètre peut modifier le fichier sans changer le schéma.

Le contenu d’un rôle est distribué par fonction. `tasks/main.yml` contient les tâches, `templates/` les modèles et `handlers/main.yml` les notifications disponibles. Les valeurs sous `defaults` se surchargent facilement. `vars` est plus prioritaire et convient aux invariants techniques, tout en restant soumis aux catégories les plus prioritaires. `meta/main.yml` décrit les dépendances, traitées avant les tâches du rôle. Donnez un préfixe par rôle pour éviter les collisions.

`ansible-galaxy role init` crée une arborescence. L’argument `name` d’un rôle peut correspondre à un rôle dans le dossier du playbook ou à un rôle installé. Les paramètres du rôle indiquent précisément la variante attendue.

[Rôles dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_reuse_roles.html)
