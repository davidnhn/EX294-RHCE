# Scénarios de déploiement — Lot 3

Chaque scénario D part d’un fichier vide ou d’un répertoire de projet vierge. L’énoncé donne les données, une durée et la preuve attendue. Les indices viennent ensuite, et la correction se trouve dans `solution/deployment.md`. Les exercices S restent disponibles pour s’entraîner à écrire des vérificateurs.

| Énoncé disponible | État à construire et à prouver | Validation locale |
| --- | --- | --- |
| [05 · Rapport matériel](../projects/05-variables-facts/07-deployment.md) | JSON par hôte, tailles triées et valeurs de repli | Trois topologies simulées avec les tâches du corrigé |
| [09 · Fichier hosts](../projects/09-files-jinja2/07-deployment.md) | Bloc géré, résolution NSS et lignes locales préservées | Contenu exact, rejeu, absence d’adresse et refus des doublons |
| [11 · Paquets](../projects/11-packages-repositories/07-deployment.md) | Profils par groupe, version RPM et dépôt signé | Structure et syntaxe |
| [12 · Comptes](../projects/12-users-groups/07-deployment.md) | Comptes, durée de vie, clés, dossier partagé et sudo | Sélection des profils avec puis sans retrait |
| [13 · Web et systemd](../projects/13-web-systemd/07-deployment.md) | Vhosts distincts et état effectif des services | Structure et syntaxe |
| [14 · Pare-feu et SELinux](../projects/14-firewalld-selinux/07-deployment.md) | Trajet privé autorisé sur web01, refusé sur web02 | Structure et syntaxe |
| [15 · LVM](../projects/15-storage-lvm/07-deployment.md) | Disque réservé, VG, LV, montages et preuve d’extension | Fixtures d’extents et de source, aucun périphérique réel modifié |
| [16 · NFS](../projects/16-nfs-network/07-deployment.md) | Export restreint, montages en lecture seule et autofs | Fixtures d’exports dont un serveur rw refusé |
| [17 · Archive](../projects/17-backup-scheduling/07-deployment.md) | Archive à la demande, contenu restauré et convergence | Création, rejeu, modification et restauration par tar |
| [18 · Socle](../projects/18-system-baseline/07-deployment.md) | Deux profils sysctl et un socle persistant | Structure et syntaxe |
| [20 · Rôles](../projects/20-collections-system-roles/07-deployment.md) | Rôle autonome et variantes timesync et SELinux | Installation locale depuis une archive et convergence de la notice |
| [24 · Ateliers](../projects/24-enterprise-infrastructure/07-deployment.md) | Deux assemblages de déploiement et de validation | Imports et périmètre des hôtes depuis un répertoire vierge |

L’exécution sur les VM **RHEL 10 reste BLOCKED**. Les essais locaux portent sur des fichiers temporaires, des inventaires et des données simulées. Les preuves OCI et Dev Containers relèvent de leur environnement distinct. Le [journal](validation.md) donne les résultats exécutés.
