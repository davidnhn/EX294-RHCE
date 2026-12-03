# Fiche · Sauvegarde, restauration et planification

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lister le contenu | `tar -tzf ARCHIVE` |
| Lire un membre | `tar -xOzf ARCHIVE catalog.txt` |
| Vérifier un timer | `systemctl list-timers ; journalctl -u ex294-backup` |
| Comparer une restauration | `sha256sum ; cmp` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.cron ansible.builtin.systemd_service community.general.archive`, `man tar`, `man flock`, `man systemd.timer` et `man journalctl`. Comparez une restauration, pas seulement la présence d’un fichier compressé.

## Révision active

1. Pourquoi fixer la date et l’UID archivés ?
2. Que mesure `cmp` après extraction ?
3. Que protège le verrou ?
4. Quel résultat pilote `changed_when` ?
5. Quelle différence entre timer actif et lancement effectué ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
