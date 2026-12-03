# Fiche environnement

| Besoin | Commande |
| --- | --- |
| Lister les profils NetworkManager | `nmcli connection show` |
| Afficher adresses et routes | `ip -br address`, `ip route` |
| Lire l’empreinte par console | `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` |
| Vérifier le disque d’un montage | `findmnt -no SOURCE /`, `lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS` |
| Contrôler machine et politique | `hostnamectl --static`, `getenforce` |
| Lire un profil | `man nm-settings-nmcli` |

## Aide hors ligne et pièges

`man ip-route`, `man nmcli`, `man lsblk`, `man ssh` et `ansible-doc -s ansible.builtin.ping`. Une adresse joignable ne suffit pas à valider l’identité.

## Révision active

1. Quel processus parle SSH dans une session Remote SSH sur control ?
2. Quel résultat prouve le choix de l’interface privée ?
3. À quoi sert le marqueur de laboratoire ?
4. Que peut ramener un snapshot de control ?
5. Pourquoi garder un accès console ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
