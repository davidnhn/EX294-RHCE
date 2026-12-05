# Examen 07 · Automatiser l’entrepôt Méridien

**Durée** 240 minutes. **Barème** 300 points. **19 tâches.**

[Fiche d’autoévaluation](self-assessment.md)

Deux quais traitent les arrivées et infra01 héberge le registre d’archives. Les VM partent d’une image 03-ready avec un disque secondaire vide de 8 Gio déjà réservé par l’opérateur sur infra01. Le contrôleur dispose des collections approuvées, du dossier `starter`, de la clé publique, du Vault de séance, du dépôt RPM signé local et de son empreinte approuvée. Le dépôt contient les outils des profils de paquets et du stockage.

Travaillez uniquement sur les trois VM identifiées. Conservez enforcing, l’accès opérateur, les contrôles GPG et les disques exclus. Vérifiez le lien stable et le relevé de réservation avant toute écriture de stockage. Le dossier `resources` contient l’outil de garde et les entrées de séance. L’absence de réservation doit interrompre la partie stockage.

| Tâche | Résultat demandé | Points |
| --- | --- | ---: |
| 07-A | Générer `/var/tmp/ex294-07/hardware.json` sur chaque VM. Décrire `node` (alias), `architecture`, `logical_cpus` et `memory_mib`. Les deux nombres sont des entiers issus des faits de la VM. | 16 |
| 07-B | Inclure le contact dans `contact` d’après les données remises. Utiliser `plateforme` lorsqu’un alias n’a pas d’entrée et montrer ce cas sur web02. | 10 |
| 07-C | Observer le noyau actif par une commande distante en lecture seule. Réutiliser la valeur renvoyée par la tâche dans le champ `kernel` du rapport. Montrer que l’observation ne déclare pas de changement. | 12 |
| 07-D | Produire `/var/tmp/ex294-07/hosts` sur les trois VM. Une ligne `IP ALIAS.meridien.test` par membre de `managed`, ordonnée par alias. Utiliser l’adresse privée de l’inventaire. | 16 |
| 07-E | Produire les rapports et la table par rendus réutilisables. Dériver les lignes d’une collection d’alias et montrer une variante des données sur un clone. | 12 |
| 07-F | Déclarer `ex294-parcel` dans `/etc/yum.repos.d/ex294-parcel.repo`. Employer l’URL `file:///…` et la clé approuvées, activer le dépôt et garder `gpgcheck=1`. | 18 |
| 07-G | Appliquer les profils depuis ce dépôt. Les deux web reçoivent `tree`, `jq` et `httpd`. Infra01 reçoit `tree` et `lsof`. Préserver les packages préexistants étrangers au sujet. | 18 |
| 07-H | Créer sur les trois VM `parcel_ingest` GID 28701, `parcel_audit` GID 28702 et `parcel_drop` GID 28703. | 14 |
| 07-I | Créer sur les trois VM `ex294parcel` UID 28711 de groupe primaire `parcel_ingest` et `ex294review` UID 28712 de groupe primaire `parcel_audit`. Chaque compte a son dossier personnel. | 16 |
| 07-J | Ajouter `parcel_drop` comme groupe secondaire aux deux comptes sans retirer d’appartenance préexistante. | 12 |
| 07-K | Appliquer à chaque compte son hash depuis le Vault fourni. Conserver la confidentialité pendant le rendu et le rejeu, même avec diff. | 20 |
| 07-L | Donner aux deux comptes la date d’expiration 2032-04-15 et enregistrer la clé publique fournie sans retrait d’autres clés. | 20 |
| 07-M | Créer `/srv/meridien-drop` root:parcel_drop et 2770. | 12 |
| 07-N | Rendre Apache actif et activé sur les deux web. `/dispatch-status.txt` retourne `Méridien disponible sur ALIAS`. Une modification réelle du fragment de configuration déclenche le rechargement, et un rejeu identique le laisse tranquille. | 16 |
| 07-O | Sur le disque réservé, utiliser une table GPT avec sa première et seule partition comme PV de `vg_ex294`. Déclarer exactement `lv_data` 4 Gio, `lv_small` 1 Gio et `lv_swap` 512 Mio. | 22 |
| 07-P | Monter `lv_data` en XFS sur `/srv/ex294-data` et `lv_small` en ext4 sur `/srv/ex294-ext4`, en écriture et persistants. Activer et déclarer `lv_swap` dans fstab. | 18 |
| 07-Q | Sur le XFS attendu, publier `/srv/ex294-data/meridien/catalog.txt` root:root 0644 avec `Inventaire des lots Méridien`. L’archive `/srv/ex294-data/meridien/archive/catalog.tar.gz` contient exactement ce fichier régulier et se restaure. | 20 |
| 07-R | Utiliser un rôle paramétrable pour rendre `/var/tmp/ex294-07/equipe`, avec `equipe=quais` sur les web et `equipe=archives` sur infra01. | 14 |
| 07-S | Montrer la convergence des livrables et la persistance du service, des montages, du swap et du témoin après reboot. Reconstruire depuis le snapshot initial avec les mêmes références opérateur. | 14 |

Rendez inventaire, point d’entrée, rôles, templates, variables, dépendances locales et preuve des choix de dépôt et de disque. Le moyen d’ouverture du Vault et les preuves opérateur restent séparés. Les lignes de texte sont terminées par un saut de ligne.

Prévoyez 25 minutes pour isoler les prérequis, 75 pour le rendu et les identités, 65 pour le service et le stockage, puis 75 pour les vérifications, la reconstruction et la remise. Avant de passer au stockage, terminez les contrôles qui ne touchent aucun bloc.
