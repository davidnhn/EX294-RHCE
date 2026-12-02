# Exercices autonomes

## E1 · Identifier le disque

Indiquez un chemin hors by-id ou un autre identifiant sans modifier les disques. Vérifiez le refus. Décrivez le lien entre le disque stable et la partition -part1.

## E2 · Étendre le volume et son FS

Préparez un témoin avec sha256sum. Augmentez la taille demandée de 2g à 3g, puis prouvez l’augmentation de LVM et de XFS en conservant l’empreinte.

## E3 · Démontrer la persistance

Redémarrez infra01. Comparez findmnt, swapon et lvs, puis rejouez le playbook avec la taille déjà atteinte.

Recherche hors ligne. Trouvez les paramètres `shrink`, `remove_extra_pvs`, `resizefs` et `state: mounted` avec ansible-doc. Lisez `man lsblk`, `man wipefs` et `man fstab`.
