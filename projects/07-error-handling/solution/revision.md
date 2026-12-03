# Correction et révision

## Construction S

Utilisez `copy` avec `validate: /usr/bin/python3 -m json.tool %s` sur `dest: '{{ playbook_dir }}/settings.json'`. Emboîtez cette tâche sous `block`. Sous `rescue`, vérifiez avec `assert` l’option d’exercice et `ansible_failed_result.msg == 'failed to validate'`, puis copiez le document valide de secours. Sous `always`, relisez avec `slurp` et analysez `content | b64decode | from_json`. Pour la preuve externe, lancez `python3 -m json.tool settings.json`. Le [micro-TP](../micro-labs/playbook.yml) contient les deux branches et les fixtures. Faites le deuxième passage normal avec la même entrée pour vérifier la convergence du candidat valide.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Lorsque l’absence est prévue par la règle métier, comme pour le chemin facultatif.
2. Le drapeau affiché. La règle ne modifie pas les effets réels de la commande.
3. Après un échec de tâche pris en charge dans le bloc, sur l’hôte concerné.
4. Pour distinguer le rejet volontaire d’une erreur de chemin ou de droits.
5. Une récupération a eu lieu. La relecture reste nécessaire pour prouver le profil final.

[Revenir à la fiche](../06-cheatsheet.md)
