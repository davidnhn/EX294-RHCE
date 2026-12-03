# Stockage, LVM et persistance

**Prérequis** — projets 00, 03 et 06, console de `infra01`, snapshot et disque dédié identifié par by-id.

**Objectifs** — suivre une allocation du disque au montage et expliquer, avant tout changement, pourquoi la garde doit accepter ou refuser.

- **HIGH** — identité du disque, capacité et montage persistant.
- **MEDIUM** — extension absolue et somme du témoin.
- **LOW** — WWN, série et comparaison des autres disques.

## Prouver chaque couche avant de passer à la suivante

`lsblk` donne l’arbre. `findmnt -no SOURCE /` désigne le support de la racine à protéger. `wipefs --no-act` lit les signatures du disque d’exercice vérifié. `pvs` prouve le PV, `vgs` le groupe et sa capacité, `lvs` les LV et leurs tailles. `findmnt` prouve la source et le type réellement montés. Une ligne de fstab prouve la configuration de boot, à confirmer après redémarrage. Le contrôleur rend `p15_partition` en ajoutant `-part1` à la chaîne by-id. La garde et les modules d’allocation exécutent leurs vérifications sur `infra01`, avant toute écriture.

La liste `p15_volumes` associe `data/2g/xfs`, `small/1g/ext4` et `swap/512m/swap`. Chaque élément est un dictionnaire. La taille `2g` est une chaîne validée par le test `match` dont les ancres délimitent la valeur entière. Transformer `2g` en `3g` demande une taille finale absolue. La preuve combine la taille finale et l’égalité des sommes du témoin avant et après. La garde vérifie aussi la capacité disponible et la provenance du VG existant.

Une partition donne un périphérique au PV. Le VG agrège de l’espace et le LV en prélève une taille. Le montage et le type de FS sont vérifiables indépendamment. `parted`, `lvg`, `lvol`, `filesystem` et `mount` couvrent des couches distinctes.

La garde refuse un disque monté, une taille inattendue, un lien non stable, une signature hors scénario ou un VG déjà présent ailleurs. La première exécution exige un disque vierge, puis réserve son identité dans `/etc/ex294-storage-id`. Les reprises acceptent seulement le chemin et la structure attendus. Un agrandissement XFS doit laisser intact le contenu. La taille absolue et `shrink: false` évitent la réduction et les extensions répétées.

Une nouvelle réservation enregistre l’alias by-id, la capacité et, si lsblk les fournit, le WWN et le numéro de série. Un chemin noyau comme `/dev/sdb` peut changer au redémarrage. Si un identifiant enregistré change ou disparaît, vérifiez l’attachement et le disque en console. Une ancienne réservation texte conserve les contrôles du lot 1. Une restauration cohérente au snapshot vierge permet de créer une réservation enrichie.

[Systèmes de fichiers RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/) · [Module filesystem](https://docs.ansible.com/projects/ansible/13/collections/community/general/filesystem_module.html)
