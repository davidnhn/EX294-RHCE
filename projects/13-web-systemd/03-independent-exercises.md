# Exercices autonomes

## E1 · Servir deux alias

Ajoutez un ServerAlias et vérifiez-le avec `curl -H 'Host: ...'`. Comparez à une requête qui vise un nom inconnu.

## E2 · État d’une unité

Examinez `systemctl cat`, `status` et `is-enabled`. Décrivez le démarrage d’une unité oneshot avec et sans RemainAfterExit.

## E3 · Valider un changement

Introduisez une faute dans une copie du vhost. Vérifiez que le service continue à répondre avec la configuration active. Corrigez la directive, rechargez et vérifiez de nouveau.

Recherche hors ligne. Cherchez `validate`, `daemon_reload`, et l’ordre des dépendances avec `man systemd.unit`.
