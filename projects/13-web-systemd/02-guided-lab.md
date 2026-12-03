# TP · Apache et unités systemd

## Dissocier requête HTTP et état de l’unité

Après le déploiement sur `web01`, prédisez le contenu avec et sans l’en-tête Host. Comparez `httpd -S`, deux appels curl (dont celui avec `Host: app.ex294.test`) et `systemctl show ex294-http-check.service -p ActiveState -p SubState -p Result`. Depuis le contrôleur, comparez le rendu de `web01` et `web02` au même nom de vhost.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez le nom `app.ex294.test` et la page par alias. Travaillez avec la trame dans une branche d’exercice.

1. Créez `/var/www/ex294-13` puis deux modèles, une page par alias et un vhost nommé sur le port 80. Testez le vhost depuis la VM avec l’en-tête Host.
2. Décrivez une unité oneshot qui attend Apache et lance curl sur le bon vhost. Activez le service Apache avant de démarrer la sonde.
3. Modifiez le nom du vhost avec `p13_server_name` et passez la même variable au correcteur. Démontrez que le redémarrage de l’unité intervient après le rechargement du serveur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/13-web-systemd/solution/site.yml
ansible-playbook projects/13-web-systemd/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
