# Déploiement D · Déployer deux profils web et leurs sondes

**Durée conseillée** — 40 min.

## Situation et prérequis

Les VM web de `03-ready` portent deux noms de démonstration distincts. Chaque nœud doit servir la page de son alias et disposer d’un service de contrôle au boot. Partez de trois fichiers vides, play, modèle Apache et modèle systemd.

## Entrées

`web01` sert `atelier.ex294.test`. `web02` sert `inventaire.ex294.test`. Le vhost nommé publie `/var/www/ex294-13`, la page contient `Projet 13` et l’alias, et la sonde `ex294-http-check.service` appelle le nom propre au nœud. Gardez SELinux enforcing.

## Résultats à démontrer

Démontrez `httpd -t` valide, chaque réponse HTTP 200 avec l’en-tête Host correspondant, l’activité et l’activation d’Apache et de la sonde. Sur une entrée modifiée, montrez la notification après changement, puis le rejeu stable avec les mêmes entrées. Après redémarrage, la sonde doit réussir et le contenu doit être lisible.

## Documentation hors ligne

`ansible-doc ansible.builtin.template ansible.builtin.systemd_service ansible.builtin.meta`, `man httpd` et `man systemd.service`.

## Indices progressifs

- Préparez la racine, le document et les candidats avant d’activer les services.
- Faites consommer les notifications avant la sonde. Séparez la relecture systemd de la recharge Apache.

[Correction séparée](solution/deployment.md)
