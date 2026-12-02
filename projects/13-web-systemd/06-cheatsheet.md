# Fiche · Apache et unités systemd

| Besoin | Commande ou mot-clé |
| --- | --- |
| Voir les vhosts | `httpd -S` |
| Vérifier la syntaxe | `httpd -t` |
| Tester un vhost | `curl -H 'Host: app.ex294.test' http://127.0.0.1/` |
| Afficher une unité et ses logs | `systemctl cat ; journalctl -u` |
