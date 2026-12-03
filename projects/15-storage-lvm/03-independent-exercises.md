# Exercices autonomes

[Déploiement D · Allouer puis étendre un volume sur le disque réservé](07-deployment.md)

## S · Construire un relevé de vérification du volume réservé

Depuis un playbook d’observation vide pour `infra01`, après le scénario de base, prouvez l’association du disque by-id, le VG dédié, le LV de données, le montage XFS et la somme du témoin. Exigez des lectures seules et zéro changement. Comparez au relevé initial avant de conclure à une extension justifiée.

1. Dessinez la chaîne disque, partition, PV, VG, LV, système de fichiers, montage.
2. Observez la source montée avant de lire le témoin. Une lecture du fichier seul pourrait viser le répertoire sous-jacent.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Identifier le disque

Indiquez un chemin hors by-id ou un autre identifiant sans modifier les disques. Vérifiez le refus. Décrivez le lien entre le disque stable et la partition -part1.

## E2 · Étendre le volume et son FS

Préparez un témoin avec sha256sum. Augmentez la taille demandée de 2g à 3g, puis prouvez l’augmentation de LVM et de XFS en conservant l’empreinte.

## E3 · Démontrer la persistance

Redémarrez infra01. Comparez findmnt, swapon et lvs, puis rejouez le playbook avec la taille déjà atteinte.

Recherche hors ligne. Trouvez les paramètres `shrink`, `remove_extra_pvs`, `resizefs` et `state: mounted` avec ansible-doc. Lisez `man lsblk`, `man wipefs` et `man fstab`.
