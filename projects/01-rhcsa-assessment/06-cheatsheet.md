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
