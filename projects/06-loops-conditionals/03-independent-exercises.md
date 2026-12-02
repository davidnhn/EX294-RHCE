# Exercices autonomes

## E1 · Ajouter une entrée

Ajoutez un marqueur `database` réservé au groupe infrastructure. Adaptez votre preuve et montrez sa présence sur un seul nœud.

## E2 · Filtrer les résultats

Ajoutez une condition à `frontend`, relevez l’attribut `skipped` sur infra01 et imprimez le nombre d’éléments réellement appliqués.

## E3 · Diagnostiquer une attente

Indiquez `p06_probe=/var/tmp/ex294-06/not-ready` sur web01. Comparez une absence de fichier dans `stat` et un hôte inaccessible.

Recherche hors ligne. Cherchez la propriété `exists` dans `ansible-doc ansible.builtin.stat` et la structure de `find` avec `ansible-doc -s`.
