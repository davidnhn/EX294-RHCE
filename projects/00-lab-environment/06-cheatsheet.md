# Fiche environnement

| Besoin | Commande |
| --- | --- |
| Lister les profils NetworkManager | `nmcli connection show` |
| Afficher adresses et routes | `ip -br address`, `ip route` |
| Lire l’empreinte par console | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` |
| Vérifier le disque d’un montage | `findmnt -no SOURCE /`, `lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS` |
| Contrôler machine et politique | `hostnamectl --static`, `getenforce` |
| Lire un profil | `man nm-settings-nmcli` |
