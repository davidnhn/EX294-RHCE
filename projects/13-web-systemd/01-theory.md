# Apache et unités systemd

**Prérequis** — Apache du projet 04, templates du projet 09, handlers du projet 08.

**Objectifs** — observer deux vhosts par l’en-tête Host et distinguer l’état de l’unité de celui de l’application.

- **HIGH** — service, vhost et validation HTTP.
- **MEDIUM** — ordre et relecture des unités systemd.
- **LOW** — sonde `oneshot` et persistance de son statut.

## Tester trois choses indépendamment

`httpd -S` indique la configuration de vhosts interprétée sur la VM. `curl -fsS -H 'Host: app.ex294.test' http://127.0.0.1/` prouve le document servi pour ce nom. Deux appels vers la même IP peuvent sélectionner deux documents différents. `systemctl is-active ex294-http-check.service` décrit la sonde. Avec `Type=oneshot` et `RemainAfterExit=yes`, elle peut rester `active (exited)` après une exécution réussie. Répétez curl pour prouver le service au moment du test.

Le contrôleur rend le nom et la page par alias. `template.validate` contrôle le vhost candidat sur la VM et `notify` déclenche le rechargement requis. `daemon_reload: true` relit les fichiers d’unité systemd. Le rechargement Apache applique sa propre configuration. `Requires=` exprime une dépendance, `After=` ordonne le lancement. Utilisez les deux si la sonde a besoin d’Apache avant son exécution.

L’en-tête Host sélectionne un vhost nommé. Une requête vers 127.0.0.1 peut donc démontrer un vhost précis sans modifier le DNS. `httpd -t` valide une configuration avant recharge. Le template peut utiliser `inventory_hostname` pour distinguer les nœuds.

Une unité oneshot exécute une commande et peut garder l’état actif avec RemainAfterExit. Requires et After décrivent respectivement une dépendance et un ordre. Après changement sur disque, daemon-reload recharge les définitions de systemd.

[Serveurs web sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/deploying_web_servers_and_reverse_proxies/)
