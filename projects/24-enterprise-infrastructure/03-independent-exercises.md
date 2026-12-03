# Exercices autonomes

[Déploiement D · Construire deux ateliers transversaux depuis un répertoire vide](07-deployment.md)

## S · Assembler un parcours de reconstruction depuis un point d’entrée vide

Dans une copie du dépôt et sur les VM préparées, créez un point d’entrée vide à la racine. Assemblez le socle, le portail protégé et NFS en réutilisant ces sous-systèmes. Démontrez le retour HTTP et le montage NFS par leurs contrôles, puis rejouez sur les trois hôtes. Faites une mesure après reboot et une seconde après retour au snapshot. Gardez le scénario de stockage en dehors de cet exercice de synthèse.

1. Écrivez pour chaque sous-système ses entrées, sa cible et sa preuve avant de choisir l’ordre.
2. Construisez aussi le point d’entrée de vérification. Il doit couvrir exactement le périmètre que vous avez construit.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Reconstruire sur base propre

Sans corriger manuellement les cibles, repartez de 03-ready puis rejouez le site. Comparez les résultats à un premier passage sur des VM différentes.

## E2 · Diagnostiquer une dérive

Modifiez un seul réglage de laboratoire sur web02. Exécutez les contrôles pour localiser la dérive. Rejouez le point d’entrée et identifiez les changements.

## E3 · Prouver l’effet d’un reboot

Redémarrez les VM une à une. Contrôlez les unités, le firewall, les montages et les catalogues. Générez un tableau preuve, alias et résultat.

Recherche hors ligne. À la lecture de `--list-tasks`, relevez les FQCN dont vous avez besoin. Pour chaque famille de tâche, retrouvez un paramètre dans ansible-doc et associez-lui une commande Linux de validation.
