# Correction et révision

## Construction S

Importez le garde commun avant les tâches. Utilisez `ansible.builtin.command: rpm -q tree` avec `changed_when: false` et enregistrez le NVR. Lisez `/etc/yum.repos.d/ex294-lab.repo` avec `slurp`. Après `b64decode`, vérifiez la section `[ex294-lab]`, l’URL et les deux options `gpgcheck = 1` et `repo_gpgcheck = 1` en acceptant les espaces autour de `=`. Comparez aussi avec `rpm -q tree` et `dnf repolist --enabled`. Le [vérificateur fourni](../tests/verify.yml) complète ce contrôle.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. L’état de la base RPM installée, dont le NVR du paquet.
2. Le premier concerne les RPM, le second les métadonnées du dépôt.
3. Pour limiter la résolution à la source prévue et savoir où rechercher une dépendance manquante.
4. La concaténation donne le nom nu, par exemple `tree`.
5. RPM satisfait déjà `state: present` à la version requise, et les fichiers du dépôt sont conformes.

[Revenir à la fiche](../06-cheatsheet.md)
