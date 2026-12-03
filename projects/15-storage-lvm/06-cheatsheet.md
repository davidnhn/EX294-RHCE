# Fiche · Stockage, LVM et persistance

| Besoin | Commande ou mot-clé |
| --- | --- |
| Identifier le support de la racine | `findmnt -no SOURCE / ; lsblk` |
| Voir les signatures sans écrire | `wipefs --no-act` |
| Voir les volumes | `pvs ; vgs ; lvs` |
| Mesurer les états persistants | `findmnt ; swapon --show ; df -T` |

## Aide hors ligne et pièges

`ansible-doc -s community.general.lvg community.general.lvol community.general.filesystem ansible.posix.mount`, `man lsblk`, `man pvs`, `man lvs`, `man findmnt`. Ne déduisez jamais l’identité du seul nom `/dev/sdX`.

## Révision active

1. Quel état faut-il lire avant le contenu du témoin ?
2. Pourquoi l’alias by-id et les signatures sont-ils deux vérifications ?
3. Qu’est-ce que `2g` dans le play ?
4. Que change une taille absolue entre deux rejeux ?
5. Pourquoi relever la capacité du VG avant de grossir ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
