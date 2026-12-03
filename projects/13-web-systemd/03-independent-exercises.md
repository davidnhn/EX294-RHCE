# Exercices autonomes

[Déploiement D · Déployer deux profils web et leurs sondes](07-deployment.md)

## S · Reconstruire la sonde d’un vhost

Depuis un playbook vide, écrivez un contrôle pour un `web01` préparé. Prouvez HTTP `200` avec le nom demandé et le texte distinctif `Projet 13 web01` dans le document. Vérifiez que la sonde systemd est active et activée au boot. Attendez `changed=0`.

1. Le 200 seul peut venir du vhost par défaut.
2. Lisez l’état et l’activation de l’unité comme deux résultats différents.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Servir deux alias

Ajoutez un ServerAlias et vérifiez-le avec `curl -H 'Host: ...'`. Comparez à une requête qui vise un nom inconnu.

## E2 · État d’une unité

Examinez `systemctl cat`, `status` et `is-enabled`. Décrivez le démarrage d’une unité oneshot avec et sans RemainAfterExit.

## E3 · Valider un changement

Introduisez une faute dans une copie du vhost. Vérifiez que le service continue à répondre avec la configuration active. Corrigez la directive, rechargez et vérifiez de nouveau.

Recherche hors ligne. Cherchez `validate`, `daemon_reload`, et l’ordre des dépendances avec `man systemd.unit`.
