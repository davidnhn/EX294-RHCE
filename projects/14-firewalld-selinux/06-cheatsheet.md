# Fiche · Firewalld et SELinux

| Besoin | Commande ou mot-clé |
| --- | --- |
| Zone de l’interface | `firewall-cmd --get-active-zones` |
| Labels de port | `semanage port -l -C` |
| Appliquer un contexte attendu | `restorecon -Rv /srv/ex294-14` |
| Diagnostiquer un refus | `ausearch -m AVC -ts recent` |
