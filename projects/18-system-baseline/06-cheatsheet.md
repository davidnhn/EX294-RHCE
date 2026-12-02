# Fiche · Socle système persistant

| Besoin | Commande ou mot-clé |
| --- | --- |
| Nom statique | `hostnamectl --static` |
| Source et état du temps | `chronyc sources -v ; chronyc tracking` |
| Valeur noyau | `sysctl -n vm.swappiness` |
| Fichier de variables persistantes | `/etc/sysctl.d/85-ex294.conf` |
