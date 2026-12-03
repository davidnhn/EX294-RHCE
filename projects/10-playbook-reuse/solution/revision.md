# Correction et révision

## Construction S

Le point d’entrée contient `- ansible.builtin.import_playbook: local.yml` à sa racine. Le fragment `msg.yml` contient une tâche `ansible.builtin.debug` qui lit `message`. Dans `local.yml`, faites un `import_tasks: msg.yml` avec `vars: {message: socle}` et le tag `socle`. Puis utilisez `include_tasks` avec `file: msg.yml`, `apply: {tags: option}`, `tags: option` sur la tâche, `vars: {message: option}` et `when: activer | default(false) | bool`. Comparez un appel normal et `--tags option -e '{"activer":true}'`. Le [play local fourni](../micro-labs/plays.yml) donne les emboîtements exacts.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Au niveau racine du point d’entrée, comme élément de sa liste.
2. Le chargement dynamique intervient pendant l’exécution.
3. Il donne le tag aux tâches découvertes dans le fragment.
4. La preuve d’exécution complète des autres fonctions et la validation d’état globale.
5. Sur le contrôleur. Les modules qu’il décrit visent ensuite les hôtes du play.

[Revenir à la fiche](../06-cheatsheet.md)
