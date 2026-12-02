# Fiche · Sauvegarde, restauration et planification

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lister le contenu | `tar -tzf ARCHIVE` |
| Lire un membre | `tar -xOzf ARCHIVE catalog.txt` |
| Vérifier un timer | `systemctl list-timers ; journalctl -u ex294-backup` |
| Comparer une restauration | `sha256sum ; cmp` |
