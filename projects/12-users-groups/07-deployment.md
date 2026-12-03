# Déploiement D · Gérer des comptes ciblés et leur cycle de vie

**Durée conseillée** — 50 min.

## Situation et prérequis

Le groupe web reçoit un éditeur et un compte temporaire. L’infrastructure reçoit un archiviste. Construisez un play depuis un fichier vide en combinant le garde, les données d’inventaire et un secret chiffré synthétique. Gardez une console de secours pour les mesures sudo.

## Entrées

[Liste de jeux d’essai](solution/vars/deployment.yml) avec comptes, UID/GID, catégories, groupes supplémentaires et date d’expiration UTC. Ajoutez un hash SHA-512 crypt stable dans Vault pour `ex294l3editor` et une clé publique du projet 03. Le retrait intervient sur une demande explicite.

## Résultats à démontrer

Prouvez que chaque compte apparaît uniquement dans son périmètre, conserve ses groupes secondaires et reçoit les paramètres d’âge attendus. Obtenez `/srv/ex294-l3-drop` avec setgid et sticky bit en `3770`. Vérifiez la permission sudo limitée à `/usr/bin/id -u`. Retirez seulement `ex294l3temp` sur demande, en préservant son home, puis démontrez un rejeu stable dans chaque mode.

## Documentation hors ligne

`ansible-doc ansible.builtin.user ansible.builtin.group ansible.posix.authorized_key`, `ansible-vault --help`, `man chage`, `man sudoers` et `man chmod`.

## Indices progressifs

- Calculez l’ensemble d’identités de l’hôte avant de créer un groupe ou un compte.
- En mode retrait, séparez les comptes à créer de celui à supprimer. Pour l’expiration, distinguez l’âge maximal du mot de passe de la date de fin du compte.

[Correction séparée](solution/deployment.md)
