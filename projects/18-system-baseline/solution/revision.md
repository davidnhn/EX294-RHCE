# Correction et révision

## Construction S

Importez le garde commun. Lisez `hostnamectl --static`, `sysctl -n vm.swappiness` et `systemctl is-active chronyd` avec `command` et `changed_when: false`. Exigez `inventory_hostname ~ '.ex294.test'`, `'20'` et `'active'`. `slurp` puis `b64decode` permettent de vérifier `vm.swappiness` à `20` dans `/etc/sysctl.d/85-ex294.conf`. `stat.stat.mode` vaut `'0640'` sur le relevé. Comparez à la [validation existante](../tests/verify.yml) et relisez `chronyc tracking` si une source approuvée a été fournie.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le play construit explicitement ce nom et le module hostname l’applique.
2. Le démon fonctionne. Une source sélectionnée et la synchronisation demandent des lectures supplémentaires.
3. Pour vérifier la valeur en mémoire et la déclaration persistante.
4. Le bloc géré prend `state: absent`.
5. La persistance après boot et, selon l’exercice, la synchronisation avec la source attendue.

[Revenir à la fiche](../06-cheatsheet.md)
