# Apache et unités systemd

L’en-tête Host sélectionne un vhost nommé. Une requête vers 127.0.0.1 peut donc démontrer un vhost précis sans modifier le DNS. `httpd -t` valide une configuration avant recharge. Le template peut utiliser `inventory_hostname` pour distinguer les nœuds.

Une unité oneshot exécute une commande et peut garder l’état actif avec RemainAfterExit. Requires et After décrivent respectivement une dépendance et un ordre. Après changement sur disque, daemon-reload recharge les définitions de systemd.

[Serveurs web sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/deploying_web_servers_and_reverse_proxies/)
