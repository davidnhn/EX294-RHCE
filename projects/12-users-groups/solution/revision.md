# Correction et révision

## Construction S

Après le garde, utilisez `ansible.builtin.command: id -u ex294ops` puis `id -Gn ex294ops` en lecture avec `changed_when: false`. Comparez `stdout` à `'27312'` et recherchez le groupe dans `stdout.split()`. `stat.stat.mode` doit valoir `'2770'` et `stat.stat.gr_name` `ex294support`. Depuis la console root de `infra01`, `runuser -u ex294ops -- sudo -n /usr/bin/id -u` doit produire `0`. Le [vérificateur](../tests/verify.yml) précise les droits attendus.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. `id` affiche le GID principal et la liste des groupes d’adhésion.
2. Les adhésions existantes hors des groupes ajoutés dans le scénario.
3. Le groupe du répertoire. Le mode propre du fichier dépend notamment de l’umask.
4. Du système de fichiers du contrôleur.
5. Pour laisser intact le mot de passe si le hash n’a pas été fourni à la tâche.

[Revenir à la fiche](../06-cheatsheet.md)
