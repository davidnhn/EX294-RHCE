# Fiche · Stockage, LVM et persistance

| Besoin | Commande ou mot-clé |
| --- | --- |
| Identifier le support de la racine | `findmnt -no SOURCE / ; lsblk` |
| Voir les signatures sans écrire | `wipefs --no-act` |
| Voir les volumes | `pvs ; vgs ; lvs` |
| Mesurer les états persistants | `findmnt ; swapon --show ; df -T` |
