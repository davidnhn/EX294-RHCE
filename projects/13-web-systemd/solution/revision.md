# Correction et révision

## Construction S

Après le garde du laboratoire, utilisez `ansible.builtin.uri` avec `url: http://127.0.0.1/`, `headers: {Host: app.ex294.test}`, `status_code: 200`, `use_proxy: false` et `return_content: true`. Enregistrez le retour et exigez `('Projet 13 ' ~ inventory_hostname) in result.content` si le résultat est enregistré sous `result`. Lisez `systemctl is-active ex294-http-check.service` et `systemctl is-enabled ex294-http-check.service` dans deux tâches `command` à `changed_when: false`. Comparez avec curl dans la console et le [vérificateur](../tests/verify.yml).

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Fixez `Host` dans une requête vers l’IP du serveur.
2. Une commande oneshot a réussi et systemd conserve son état actif.
3. Le premier règle l’ordre. Le second exprime le lien de dépendance.
4. Les deux interprètent des fichiers séparés, téléchargés sur la même cible.
5. Une requête avec le bon nom de vhost et vérification de la réponse.

[Revenir à la fiche](../06-cheatsheet.md)
