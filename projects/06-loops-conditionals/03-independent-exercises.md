# Exercices autonomes

## S · Composer la sélection et mesurer ce qui a été exécuté

Écrivez un playbook vide pour `micro_lab`. Déclarez une liste d’objets `os` (tous), `frontend` (web) et `database` (infrastructure). Obtenez `['os', 'frontend']` sur web et `['os', 'database']` sur infrastructure, trois résultats par alias et un élément omis. Gardez le play en lecture et affichage.

1. Écrivez les deux listes attendues avant de choisir la forme des objets et la condition.
2. Conservez séparément le résultat de la boucle et la liste des noms dont la tâche a abouti.

[Correction séparée](solution/revision.md#construction-s)

Utilisez le micro-TP pour A et les VM `03-ready` pour E1 à E3. Établissez votre preuve avant de consulter les [corrections séparées](solution/exercices.md).

## A · Compter les exécutions et les omissions

Dans le micro-TP, imprimez le nombre d’éléments évalués, exécutés et omis par hôte à partir des retours de boucle. Vérifiez que la somme des deux derniers nombres correspond au premier. Le résultat doit distinguer les deux alias, avec trois éléments observés sur chacun.

1. Partez de l’enveloppe `register`. Quelle liste a gardé les sauts ?
2. Calculez la taille de `results` et de la liste filtrée. Déduisez les omissions puis vérifiez les nombres attendus avec `assert` sur les deux alias.

## E1 · Ajouter une entrée

Ajoutez un marqueur `database` réservé au groupe infrastructure. Adaptez votre preuve et montrez sa présence sur un seul nœud.

1. Ajoutez une catégorie, puis évaluez l’appartenance au groupe pour cette catégorie. Prévoyez la suppression d’un marqueur devenu hors périmètre.
2. Adaptez le contrôle indépendant des noms et du contenu. Dressez la liste exacte des fichiers attendus sur un web et sur `infra01` avant de lancer les tests.

## E2 · Filtrer les résultats

Ajoutez une condition à `frontend`, relevez l’attribut `skipped` sur infra01 et imprimez le nombre d’éléments réellement appliqués.

1. Ajoutez un booléen d’activation qui ne concerne que le contrôle web. Essayez avec sa valeur par défaut.
2. Lisez le résultat brut de `frontend` sous `results` puis comparez la longueur avant et après l’exclusion des sauts.

## E3 · Diagnostiquer une attente

Indiquez `p06_probe=/var/tmp/ex294-06/not-ready` sur web01. Comparez une absence de fichier dans `stat` et un hôte inaccessible.

1. Vérifiez que le chemin témoin est absent et relevez les relances avec `--limit web01`.
2. Lisez `stat.exists` dans le résultat et recherchez le premier événement `unreachable` dans le cas où SSH ne peut pas se connecter. Quel événement fournit une observation exploitable sur le fichier ?
