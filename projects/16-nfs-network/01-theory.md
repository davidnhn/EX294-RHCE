# NFS, réseau et autofs

**Prérequis** — projets 03, 14 et 15 pour les notions de montage, `infra01` et les deux clients web.

**Objectifs** — prouver séparément l’autorisation serveur et les options du montage client, y compris autofs après accès.

- **HIGH** — exports NFS ciblés et montage persistant.
- **MEDIUM** — réseau, autofs et vérification des deux côtés.
- **LOW** — lecture des options effectives du serveur.

## Séparer la politique du serveur du comportement client

Sur `infra01`, `exportfs -v` montre le chemin exporté, les clients et les options réellement chargées. Sur `web01`, `findmnt -no SOURCE,FSTYPE,OPTIONS /mnt/ex294-nfs` donne l’état du montage. Un client peut monter en `ro` un serveur qui autorise `rw`. Il faut donc exiger `ro` et `root_squash` dans l’export réel pour les seuls clients attendus. Pour autofs, `systemctl is-active autofs` observe le démon et `is-enabled` le boot. Accédez ensuite à la clé avant de lire le point de montage.

Le contrôleur part de `groups['webservers']`, liste `['web01', 'web02']`. Pour chaque chaîne, `map('extract', hostvars, 'ansible_host')` extrait le champ d’adresse du dictionnaire d’hôte. `list` donne `['192.168.56.11', '192.168.56.12']`. Le serveur lit l’export rendu par le play. Les tâches clients déclarent le montage via `ansible.posix.mount` et déploient les cartes. Une erreur de route, une politique d’export ou une carte inexacte produisent des symptômes différents.

Le serveur déclare le droit d’export, les groupes clients et les options comme root_squash. Le client choisit son point de montage et ses options locales. `_netdev` informe systemd de la dépendance au réseau. `nofail` permet au boot de continuer quand le serveur n’est pas disponible. Dans ce cas, vérifiez l’état réellement monté après la remise en service.

Autofs déclenche un montage à la lecture d’une clé. Une carte maîtresse fixe le répertoire, et une carte indirecte donne la destination pour chaque clé. Résolution, routage, port TCP et options de montage se diagnostiquent séparément.

[Systèmes de fichiers et NFS sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_file_systems/)
