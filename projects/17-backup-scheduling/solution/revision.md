# Correction et révision

## Construction S

Utilisez `set -euo pipefail`. Appelez le [script d’archive](files/backup.sh) avec les dossiers source et destination préparés. Puis exécutez `tar -xOzf "$dest/catalog.tar.gz" catalog.txt | cmp - "$reference"`, en prenant comme `reference` la source ou une copie préalablement conservée. Le code est 0 sur identité et non nul sur divergence. Après un premier passage, comparez la sortie du producteur à `UNCHANGED` et le SHA-256 avant/après. Sur VM, utilisez en plus `systemctl list-timers ex294-backup.timer` et le journal.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Pour que des métadonnées variables ne fassent pas varier l’archive entre deux passages identiques.
2. L’identité des octets restaurés et de la référence.
3. Deux déclenchements ne peuvent pas publier simultanément la même destination.
4. La chaîne `UPDATED`, qui signale la publication d’une nouvelle archive.
5. Le timer peut attendre sa première échéance. Le journal de son unité montre le lancement réel.

[Revenir à la fiche](../06-cheatsheet.md)
