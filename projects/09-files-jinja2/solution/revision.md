# Correction et révision

## Construction S

Pour les deux objets `{name: alpha, active: true}` et `{name: beta, active: false}`, reprenez la boucle et le test du [modèle local](../micro-labs/catalog.txt.j2). Dans votre play, utilisez `template.src` pour ce modèle et `template.dest` pour `{{ playbook_dir }}/actifs.txt`. Sur `options.conf` utilisez `lineinfile` avec `regexp: '^feature='` et `line: feature=on`, puis `blockinfile` avec `marker: '# {mark} EX294'` et les deux propriétés. Gardez un `copy` initial avec `force: false` si le play doit créer le fichier. Vérifiez avec `grep -Fx` sur les lignes et `grep -c '^# BEGIN EX294$' options.conf`. Le résultat attendu est un bloc.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le contrôleur rend Jinja pour chaque hôte. Le module compare et applique sur la cible.
2. Une liste de dictionnaires contenant notamment le chemin de chaque fichier.
3. Pour analyser les octets dans le play. Utilisez fetch si vous voulez les écrire sur le contrôleur.
4. Le module distingue l’ouverture de la fermeture et retrouve le même bloc au rejeu.
5. `preserve=operator`. Son maintien prouve que l’édition est ciblée.

[Revenir à la fiche](../06-cheatsheet.md)
