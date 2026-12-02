# Rôles réutilisables

Le contenu d’un rôle est distribué par fonction. `tasks/main.yml` contient les tâches, `templates/` les modèles et `handlers/main.yml` les notifications disponibles. Les valeurs sous `defaults` se surchargent facilement. `vars` est plus prioritaire et convient aux invariants techniques, tout en restant soumis aux catégories les plus prioritaires. `meta/main.yml` décrit les dépendances, traitées avant les tâches du rôle. Donnez un préfixe par rôle pour éviter les collisions.

`ansible-galaxy role init` crée une arborescence. L’argument `name` d’un rôle peut correspondre à un rôle dans le dossier du playbook ou à un rôle installé. Les paramètres du rôle indiquent précisément la variante attendue.

[Rôles dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_reuse_roles.html)
