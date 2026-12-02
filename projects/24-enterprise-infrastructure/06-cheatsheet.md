# Fiche · Infrastructure multi-serveurs

| Besoin | Commande ou mot-clé |
| --- | --- |
| Voir les hôtes et l’ordre des tâches | `ansible-playbook --list-hosts ; --list-tasks` |
| Diagnostiquer un symptôme | `journalctl -u UNITE ; ss -ltn` |
| Vérifier les montages | `findmnt ; lvs ; exportfs -v` |
| Tester l’état après reboot | `systemctl is-enabled ; firewall-cmd --permanent` |
