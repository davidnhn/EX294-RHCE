# Examen 03 · Infrastructure d’une médiathèque

**Durée** 240 minutes. **Barème** 300 points.

## État initial

Restaurez 03-ready sur les trois VM et le disque secondaire de 8 Gio. Le disque est vide et son lien by-id a été consigné par l’opérateur. Le siège peut utiliser les dépôts approuvés et les collections téléchargées à l’avance. Les trois VM sont en enforcing.

## Énoncé

### 1 · Socle

Sur chaque VM, utilisez le nom statique `ALIAS.media.ex294.test`, chronyd actif et activé et `vm.swappiness=25` effectif et persistant.

### 2 · Stockage

Sur le disque dédié d’infra01, utilisez une table GPT avec une seule partition, la première, comme PV de `vg_ex294`. Créez exactement `lv_data` de 3 Gio en XFS sur `/srv/ex294-data`, `lv_small` de 1 Gio en ext4 sur `/srv/ex294-ext4` et `lv_swap` de 512 Mio. Déclarez les deux montages en écriture et le swap dans fstab. Activez le swap et déposez `Médiathèque EX294` dans `/srv/ex294-data/mediatheque.txt` en root:root 0644. Préservez tout autre disque. La réservation du lien stable et du disque est un prérequis opérateur de sécurité. Son absence bloque cette partie de la collecte.

### 3 · Distribution

Exportez `/srv/ex294-share16` en lecture seule aux deux web sous `nfs.ex294.test` et conservez `root_squash`. Le fichier `catalog.txt` contient `Catalogue NFS EX294`. La lecture réussit dans `/mnt/ex294-nfs` et `/srv/ex294-automount/catalog`. Le premier montage est persistant, le second déclenché à la demande via autofs actif et activé.

### 4 · HTTP

Sur les deux web, Apache activé sert `/mediatheque.txt` avec la ligne `Médiathèque ALIAS`.

### 5 · Archive

Sur infra01, `ex294-backup.timer` génère `/var/lib/ex294-17/archive/catalog.tar.gz`. Une extraction de `catalog.txt` donne `Inventaire médiathèque`.

### 6 · Rôle

Rendez `/var/lib/ex294-catalog/catalog.json` avec les champs JSON `environment` à `mediatheque` et `node` égal à l’alias. Utilisez un rôle réutilisable.

### 7 · Persistance

Prouvez le résultat après redémarrage, dont XFS et NFS, avec SELinux enforcing.

## Réussite

| Compétence | Critère | Points |
| --- | --- | ---: |
| 03-A | Socle système persistant | 45 |
| 03-B | LVM, XFS, ext4 et swap | 60 |
| 03-C | Partage NFS et autofs | 55 |
| 03-D | Site et démarrage par systemd | 40 |
| 03-E | Archive restaurable et timer | 35 |
| 03-F | Catalogue issu d’un rôle | 30 |
| 03-G | Sécurité et persistance mesurée | 10 |
| 03-H | Convergence et reconstruction | 25 |

Rendez le point d’entrée, le rôle et les ressources du scénario. L’opérateur fournit le lien stable du disque dédié au correcteur. Le témoin doit rester sur le XFS attendu, et l’observation après reboot s’effectue avant toute réparation. [Protocole](../../docs/grader.md) · [Restauration](reset/README.md)
