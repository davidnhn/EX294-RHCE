# Correction et révision

## Construction S

Déclarez une variable de contenu, deux `ansible.builtin.copy` vers `fragment-1` et `fragment-2` avec `mode: '0644'` et `notify: appliquer`. Déclarez sous `handlers` une tâche `listen: appliquer` qui utilise `copy` pour écrire `applique.txt` au même contenu. Après les deux copies, ajoutez `ansible.builtin.meta: flush_handlers` et une lecture `slurp` comparée au contenu attendu. Le [micro-TP](../micro-labs/playbook.yml) montre ce câblage et son assertion. Contrôlez séparément la trace, `cat applique.txt` et le récapitulatif du second passage.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le handler est mis en attente une seule fois par hôte pour un cycle de traitement.
2. Cela garantit que le service tourne même si aucun fichier ne change.
3. Le nouvel en-tête dépend du rechargement. Le vidage respecte cette dépendance.
4. La déduplication est orchestrée sur le contrôleur. Le rechargement a lieu sur la VM.
5. La même réponse HTTP et l’absence de notification déclenchée par les fichiers inchangés.

[Revenir à la fiche](../06-cheatsheet.md)
