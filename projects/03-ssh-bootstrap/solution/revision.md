# Correction et révision

## Construction S

Dans le play `hosts: web01` avec `gather_facts: false`, ajoutez en `pre_tasks` un `ansible.builtin.import_tasks: lab/tasks/assert-managed.yml`. Copiez le principe des deux lectures du [vérificateur](../tests/verify.yml). Utilisez `ansible.builtin.command: id -un` sans élévation et `ansible.builtin.command: id -u` avec `become: true`, chaque fois avec `changed_when: false` et un `register` distinct. Une tâche `ansible.builtin.assert` compare `connected.stdout == 'automation'` et `elevated.stdout == '0'`. Lancez après le TP sur `web01` avec la clé d’automatisation et vérifiez aussi `id` depuis la connexion SSH approuvée.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. L’identité cryptographique de l’hôte à partir d’une empreinte vérifiée et mémorisée dans known_hosts.
2. Sur le contrôleur, protégée et hors dépôt.
3. Le transport fonctionne, mais le module dépend encore de l’interpréteur Python attendu.
4. L’UID réel après élévation non interactive, ou un échec de la politique sudo.
5. Au fichier temporaire testé sur la cible avant la copie finale.

[Revenir à la fiche](../06-cheatsheet.md)
