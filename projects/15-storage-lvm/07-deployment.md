# Déploiement D · Allouer puis étendre un volume sur le disque réservé

**Durée conseillée** — 55 min.

## Situation et prérequis

Depuis la console de `infra01`, trouvez le disque d’exercice auprès du plan VirtualBox et de son lien by-id. Disposez du snapshot de retour, de la référence des disques et du garde des lots précédents. Écrivez un play depuis un fichier vide pour enchaîner les tâches de préparation et d’allocation validées.

## Entrées

Un disque d’exercice exclusivement réservé à `vg_ex294`. Demande initiale `2g` pour XFS, `1g` pour ext4 et `512m` pour swap. La demande suivante porte XFS à `3g`. Les branches VG absent, VG existant, manque d’extents et source étrangère sont vérifiées par les fixtures locales.

## Résultats à démontrer

Prouvez le PV exact, le VG, les trois tailles, les sources montées, les entrées fstab et le swap. Mesurez l’empreinte d’un témoin avant extension. Après l’extension absolue, démontrez les mêmes octets, la taille et la convergence. Exercez les refus de capacité et de source avec données simulées, sans modifier un second disque.

## Documentation hors ligne

`ansible-doc community.general.lvg community.general.lvol community.general.filesystem ansible.posix.mount`, `man findmnt`, `man pvs` et `man vgs`.

## Indices progressifs

- Le plan d’extents doit précéder les tâches d’allocation. Faites le lien entre le disque by-id, le PV et chaque LV.
- Le point de montage peut contenir un document même si sa source est erronée. Mesurez le périphérique avant le contenu du témoin.

[Correction séparée](solution/deployment.md)
