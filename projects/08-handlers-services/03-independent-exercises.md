# Exercices autonomes

## S · Construire un handler déclenché par deux fragments

Écrivez un play local depuis un fichier vide dans un dossier temporaire. Deux fragments de texte doivent signaler le même sujet, dont le handler écrit `applique.txt`. Après traitement, prouvez les octets du résultat. Exigez un seul handler au premier passage, aucun au rejeu et un au changement de valeur.

1. Faites converger séparément les deux fragments vers la donnée d’entrée.
2. La preuve située dans le play a besoin que les notifications soient consommées.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Observer la notification

Appliquez le même titre deux fois. Relevez quand la tâche de rechargement apparaît et comparez la réponse HTTP.

## E2 · Provoquer une erreur de syntaxe

Sur la VM web01, copiez la fixture dans un dossier de travail. Passez son chemin à `httpd -t -c 'Include /chemin/de/la/fixture'`. Comparez les en-têtes avant et après le test.

## E3 · Faire échouer une tâche après notification

Dans un play de démonstration isolé et sur web01, placez une tâche `fail` après la configuration et avant le flush. Comparez avec `--force-handlers`. Rétablissez le fichier et vérifiez les en-têtes.

Recherche hors ligne. Retrouvez le champ `state` de `systemd_service` et les options de `httpd` avec `httpd -h` ou sa page de manuel.
