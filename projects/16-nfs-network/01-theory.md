# NFS, réseau et autofs

Le serveur déclare le droit d’export, les groupes clients et les options comme root_squash. Le client choisit son point de montage et ses options locales. `_netdev` informe systemd de la dépendance au réseau. `nofail` permet au boot de continuer quand le serveur n’est pas disponible. Dans ce cas, vérifiez l’état réellement monté après la remise en service.

Autofs déclenche un montage à la lecture d’une clé. Une carte maîtresse fixe le répertoire, et une carte indirecte donne la destination pour chaque clé. Résolution, routage, port TCP et options de montage se diagnostiquent séparément.

[Systèmes de fichiers et NFS sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_file_systems/)
