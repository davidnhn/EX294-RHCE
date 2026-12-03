# Exercices autonomes

[Déploiement D · Archiver à la demande et prouver la restauration](07-deployment.md)

## S · Écrire un rapport de restauration autonome

Depuis un script Bash vide dans le dossier temporaire, exécutez la sauvegarde fournie, restaurez le témoin sans écraser la source et comparez-le. Le contrôle doit réussir sur un contenu identique et échouer si le témoin de référence diverge. Prouvez `UNCHANGED` au rejeu avant de planifier sur VM.

1. Gardez la publication et la lecture de référence dans des étapes distinctes.
2. Choisissez le code retour du shell qui porte la preuve de comparaison.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Restaurer une archive

Extrayez le seul membre catalog.txt dans un dossier d’exercice vide. Comparez le fichier et son propriétaire sans écraser la donnée source.

## E2 · Comparer les deux planifications

Relevez la prochaine occurrence et modifiez le contenu du catalogue. Observez la publication et les journaux cron et systemd.

## E3 · Vérifier la convergence

Calculez l’empreinte de l’archive après deux passages. Modifiez le catalogue, déclenchez l’unité et expliquez le changement d’empreinte.

Recherche hors ligne. Trouvez les options `cron_file` et `user`. Lisez `man tar`, `man flock`, `man systemd.timer` et `man systemd.time`.
