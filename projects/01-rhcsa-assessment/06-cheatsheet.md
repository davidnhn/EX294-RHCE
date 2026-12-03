# Fiche RHCSA

| Périmètre | Contrôles utiles |
| --- | --- |
| Texte et attributs | `grep -x`, `stat -c '%a %i'`, `namei -l`, `readlink` |
| Dépôts et paquets | `dnf repolist`, `rpm -q`, `rpmkeys --checksig`, `flatpak --user list` |
| Démarrage | `systemctl get-default`, `journalctl --list-boots`, `grubby --info=DEFAULT` |
| Stockage | `lsblk -f`, `lvs`, `findmnt --verify`, `swapon --show` |
| Réseau | `nmcli dev status`, `ip route`, `getent hosts`, `ss -ltn` |
| Comptes | `id`, `getent passwd`, `chage -l`, `visudo -c` |
| Sécurité | `getenforce`, `ls -Z`, `matchpathcon -V`, `firewall-cmd --get-active-zones` |
| Planification | `atq`, `crontab -l`, `systemctl list-timers`, `chronyc tracking` |

## Aide hors ligne et pièges

`man bash`, `man grep`, `man systemctl`, `man findmnt` et `ansible-doc ansible.builtin.command`. Distinguez code retour, stdout, état actif et configuration au boot.

## Révision active

1. Pourquoi `grep active` sélectionne-t-il `inactive` ?
2. Quand lire `$?` ?
3. Comment prouver qu’un service persiste ?
4. Quel effet une conduite de pipeline peut-elle avoir sur un compteur shell ?
5. Que signifie un code 1 de grep ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
