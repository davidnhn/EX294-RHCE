# Correction et révision

## Construction S

Après le garde, enregistrez quatre lectures `command` avec `changed_when: false`. Interrogez `firewall-cmd --zone=internal --query-port=18094/tcp` avec puis sans `--permanent`, `getenforce` et `matchpathcon -V /srv/ex294-14/index.html`. Exigez `yes` pour les règles et `Enforcing`, et le succès de `matchpathcon`. Terminez depuis `control` avec `curl -fsS http://192.168.56.11:18094/` et retrouvez `Projet 14 web01`. Le [contrôle fourni](../tests/verify.yml) ajoute le réglage de port SELinux et le booléen.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. La configuration persistante. L’interrogation sans l’option mesure l’état en mémoire.
2. La règle persistante existe, mais le contexte sur le fichier doit être appliqué.
3. `ss -ltn` sur la cible.
4. Elle emprunte le réseau et la zone privée réellement concernés.
5. La politique SELinux est appliquée. Les contextes et le port doivent encore correspondre au scénario.

[Revenir à la fiche](../06-cheatsheet.md)
