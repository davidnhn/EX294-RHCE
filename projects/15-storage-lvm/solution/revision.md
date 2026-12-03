# Correction et révision

## Construction S

Insérez le garde du laboratoire et utilisez des tâches `command` à `changed_when: false` pour `lsblk --json`, `pvs --reportformat json`, `lvs --reportformat json` et `findmnt -n -o SOURCE,FSTYPE /srv/ex294-data`. Les retours JSON passent de `stdout` texte à leur dictionnaire avec `from_json`. Comparez le PV au lien de partition vérifié, le VG et le LV aux noms du [vérificateur](../tests/verify.yml) et la taille au scénario. Avec `stat` et `checksum_algorithm: sha256`, comparez le témoin à sa somme initiale uniquement après preuve de la source. Pour la persistance, rejouez le contrôle après le redémarrage prévu par le TP.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. La présence du montage avec la source exacte et le type XFS attendus.
2. L’un identifie le disque attendu. Les signatures révèlent ce qu’il contient déjà.
3. Une chaîne de politique de taille qui doit passer une validation complète.
4. Une fois atteinte, elle ne demande plus une extension supplémentaire.
5. Pour vérifier que l’ensemble des allocations prévues tient avant de modifier les volumes.

[Revenir à la fiche](../06-cheatsheet.md)
