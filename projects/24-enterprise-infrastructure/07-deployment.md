# Déploiement D · Construire deux ateliers transversaux depuis un répertoire vide

**Durée conseillée** — 45 min par atelier, hors préparation des VM et des données.

## Situation et prérequis

Le dépôt fournit des sous-systèmes et leurs interfaces. Sur `03-ready`, créez un répertoire de projet vide, puis votre propre `ansible.cfg`, un inventaire statique, un point d’entrée et une validation indépendante. Travaillez un atelier à la fois sur un snapshot propre.

## Entrées

**Atelier web.** Dépôt signé de 11-D, hash de 12-D, clé de l’opérateur, noms de vhost `editeur.ex294.test` et `archives.ex294.test` et bloc hosts généré depuis les alias.

**Atelier réseau.** Socle de 18-D, port 18094 autorisé seulement vers web01, et NFS à la demande sous le nom `partage-atelier.ex294.test`.

## Résultats à démontrer

Pour le web, démontrez l’état RPM du groupe, les comptes et permissions, la résolution et la réponse ou l’activation des services. Pour le réseau, démontrez deux profils sysctl, la lecture locale sur les deux web, un accès contrôleur positif et un refus, et le catalogue NFS servi et consommé en lecture seule. Sur les trois alias, vérifiez un rejeu convergent et les preuves après reboot. Réalisez ensuite une variation de nom ou d’entrée de votre choix et expliquez les tâches qui changent.

## Documentation hors ligne

`ansible-doc ansible.builtin.import_playbook`, `ansible-inventory --help`, `ansible-playbook --help`, `man curl` et `man findmnt`. Les chapitres des projets composants indiquent les commandes spécialisées.

## Indices progressifs

- Écrivez d’abord une table entrée, groupe, service et preuve. Séparez le fichier qui applique du fichier qui observe.
- Les imports sont chargés à la lecture. Indiquez le chemin du dépôt contenant les composants et passez les mêmes options au contrôle.

[Correction séparée](solution/deployment.md)
