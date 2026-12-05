# Construire le parc en dix étapes

Travaillez d’abord dans un workspace de construction. Pour chaque étape, annoncez les cibles et le résultat attendu, écrivez un petit play, puis comparez au corrigé indiqué. La [variante complète](site.yml) sert à intégrer les fragments. Les vérifications locales ne touchent aucune VM. Les tâches en écriture de ce parcours supposent une identité attestée sur les trois VM et un snapshot de formation.

## 1 · Inventaire et configuration

- **Objectif et prérequis.** Séparer les deux web d’infra01, avec le venv du parcours et les adresses attestées à la console.
- **Architecture et travail.** Dans un dossier vide, décrire les trois alias, deux groupes et un groupe parent `managed`. Régler la confiance SSH et l’inventaire par défaut. Chercher quel fichier Core charge depuis deux répertoires.
- **Indices.** 1. Dessiner le parent et ses enfants. 2. Essayer `ansible-inventory -i FICHIER --graph`. 3. Mettre le chemin dans `ansible.cfg` et ajouter un garde sur les hôtes réellement sélectionnés.
- **Documentation hors ligne.** `ansible-doc -t inventory ansible.builtin.yaml`, `ansible-config list` et `ansible-playbook --help`.
- **Correction.** [Inventaire](inventories/hosts.yml), [configuration](ansible.cfg) et [garde de périmètre](tasks/scope.yml). `groups` décrit l’inventaire, `ansible_play_hosts_all` la sélection après application de `--limit`.
- **Résultat et contrôle.** Le graphe présente les trois alias et `--list-hosts` vérifie chaque play. Sur un poste sans accès aux VM, lancez le test de périmètre avec `--limit web01`, qui doit échouer avant SSH.
- **Erreur fréquente.** Comparer uniquement le contenu du YAML alors qu’une variable d’environnement désigne un autre fichier.

## 2 · Socle commun

- **Objectif et prérequis.** Fixer un paramètre noyau et faire démarrer les services de base. Le play vérifie le marqueur, la version RHEL et la disponibilité des paquets du dépôt de l’étape 3 avant de toucher l’état.
- **Architecture et travail.** Deux états doivent coïncider, la valeur dans le noyau et celle déclarée sous `/etc/sysctl.d`. Décrivez aussi l’état actuel et le démarrage des services.
- **Indices.** 1. Mesurer `sysctl -n vm.swappiness`. 2. Chercher le paramètre qui écrit un fichier séparé. 3. Traiter chaque service distinctement.
- **Documentation hors ligne.** `ansible-doc ansible.posix.sysctl`, `ansible-doc ansible.builtin.systemd_service`, `man sysctl.d`.
- **Correction.** [Socle](roles/enterprise_baseline/tasks/main.yml). Le module compare la valeur du noyau et celle du fichier. Le service utilise `state: started` et `enabled: true`, deux propriétés distinctes.
- **Résultat et contrôle.** Valeur 25, `chronyd` et `firewalld` actifs et activés, `getenforce` affiche `Enforcing`.
- **Erreur fréquente.** Utiliser `restarted` à chaque passage ou examiner uniquement le fichier sysctl. Un fichier chargé plus tard peut gagner au reboot.

## 3 · Dépôt et profils de paquets

- **Objectif et prérequis.** Installer depuis des RPM locaux, avec métadonnées et paquets signés, une clé de séance et son empreinte attestée. Vérifier la clé avant l’import.
- **Architecture et travail.** La liste commune est complétée par chaque groupe. Comparez les transactions web et infra01, en excluant les autres dépôts de ces transactions.
- **Indices.** 1. Mesurer le SHA-256 du fichier de clé. 2. Rechercher les deux paramètres GPG du dépôt. 3. Construire une liste unique avec le profil commun et celui du groupe.
- **Documentation hors ligne.** `ansible-doc ansible.builtin.rpm_key`, `ansible-doc ansible.builtin.yum_repository`, `ansible-doc ansible.builtin.dnf`, `man dnf.conf`.
- **Correction.** [Vérification de clé](roles/enterprise_repositories/tasks/verify-key.yml), [déclaration du dépôt](roles/enterprise_repositories/tasks/main.yml) et [profil de paquets](roles/enterprise_packages/tasks/main.yml). Observez les listes intermédiaires dans l’[atelier variables](variables.md).
- **Résultat et contrôle.** `rpm -q httpd autofs` sur les web, `rpm -q lsof` sur infra01. Lire les deux options GPG et observer une transaction sur une base propre.
- **Erreur fréquente.** Un `state: present` sur un paquet préinstallé peut rendre le play vert sans exercer le dépôt.

## 4 · Identités et secrets

- **Objectif et prérequis.** Créer un compte applicatif et une délégation limitée. Préparer une clé publique dédiée et générer un nouveau Vault de séance.
- **Architecture et travail.** Le groupe du répertoire est hérité par setgid. Le compte opérateur reste celui du bootstrap. Le jeton applicatif a un fichier de livraison root uniquement.
- **Indices.** 1. Distinguer mot de passe verrouillé et accès par clé. 2. Valider le fragment sudoers avant installation. 3. Chiffrer le jeton et masquer la tâche qui le déploie.
- **Documentation hors ligne.** `ansible-doc ansible.builtin.user`, `ansible-doc ansible.posix.authorized_key`, `ansible-vault encrypt --help`, `man sudoers`.
- **Correction.** [Comptes et droits](roles/enterprise_accounts/tasks/main.yml), [règle sudoers](roles/enterprise_accounts/files/ex294-enterprise.sudoers) et [générateur Vault](prepare-vault.sh). `exclusive: false` préserve les clés existantes du compte applicatif.
- **Résultat et contrôle.** `id ex294service` et `stat -c '%U:%G %a' /srv/ex294-enterprise-ops` montrent le contrat. Sous l’identité applicative, `sudo -n /usr/bin/id -u` donne `0`. La vérification négative porte sur `/usr/bin/true`. Le jeton correspond à l’empreinte indépendante.
- **Erreur fréquente.** Afficher le jeton via `debug` ou tester la délégation alors que le terminal est déjà root.

## 5 · Portails web et SELinux

- **Objectif et prérequis.** Servir deux textes distincts sous la même URL, avec un dépôt fonctionnel, la zone `internal` et la documentation locale du RPM System Roles.
- **Architecture et travail.** L’alias Apache désigne une racine dédiée. Le rôle SELinux déclare son type puis réétiquette. Firewalld autorise HTTP dans la zone privée.
- **Indices.** 1. Rendre un fichier différent par alias. 2. Valider le fragment et déclencher un handler seulement sur modification. 3. Vérifier contexte effectif, règle déclarée et chemin réseau.
- **Documentation hors ligne.** `ansible-doc ansible.builtin.template`, `ansible-doc -t keyword notify`, `ansible-doc ansible.posix.firewalld`, README SELinux de `rpm -ql rhel-system-roles`.
- **Correction.** [Rôle web](roles/enterprise_web/tasks/main.yml), [page](roles/enterprise_web/templates/status.txt.j2), [fragment](roles/enterprise_web/templates/enterprise.conf.j2) et [handler](roles/enterprise_web/handlers/main.yml).
- **Résultat et contrôle.** Depuis infra01, `curl --noproxy '*' http://IP_WEB/entreprise/status.txt` renvoie une ligne par site. `matchpathcon` et `stat -c %C` montrent le type attendu. Changez l’environnement sur un clone et observez le rechargement, puis le passage suivant.
- **Erreur fréquente.** Une réponse sur loopback ne prouve ni le trajet privé ni la zone utilisée. Une étiquette posée une fois peut disparaître au réétiquetage.

## 6 · Stockage facultatif

- **Objectif et prérequis.** Allouer uniquement le disque vide réservé à infra01. Utilisez la console, le lien by-id et le marqueur root 0600. Gardez cette étape désactivée sans ces preuves.
- **Architecture et travail.** Disque réservé → partition GPT → PV → VG → trois LV. Relevez les autres disques avant et après. Le témoin est écrit seulement après contrôle des sources et tailles.
- **Indices.** 1. Inventorier avec `lsblk` et `wipefs -n`. 2. Distinguer taille du LV, type et taille du FS. 3. Comparer les sources du noyau et de fstab avant de publier.
- **Documentation hors ligne.** `ansible-doc community.general.parted`, `ansible-doc community.general.lvg`, `ansible-doc community.general.lvol`, `man findmnt`.
- **Correction.** [Garde et allocation](roles/enterprise_storage/tasks/main.yml), [préparation](roles/enterprise_storage/tasks/prepare.yml), [montages](roles/enterprise_storage/tasks/allocate.yml). L’opérateur initialise la réservation depuis la console d’infra01 en exécutant le [script du rôle](roles/enterprise_storage/files/inspect_disk.py) avec le lien by-id attesté pour seul argument. Le déploiement utilise son mode `guard-reserved`.
- **Résultat et contrôle.** XFS et ext4 montés et persistants, swap actif et déclaré, témoin lisible. Le vérificateur natif contrôle les sources, les géométries et la réservation.
- **Erreur fréquente.** Un lien `/dev/sdX` varie et un simple test de chemin peut publier sur le système au lieu du LV. Utilisez un snapshot neuf pour changer la taille de l’exercice.

## 7 · NFS et autofs

- **Objectif et prérequis.** Faire lire le même catalogue aux deux web après confirmation de la zone privée et du fonctionnement serveur.
- **Architecture et travail.** Un export autorise deux IP exactes en `ro,root_squash`. Les clients utilisent NFSv4 pour le montage fixe et demandent le montage indirect au premier accès.
- **Indices.** 1. Vérifier l’export côté serveur avant le client. 2. Comparer `findmnt --fstab` et `findmnt --kernel`. 3. Provoquer la lecture de la carte indirecte.
- **Documentation hors ligne.** `man exports`, `man 5 auto.master`, `ansible-doc ansible.posix.mount`, `man nfs`.
- **Correction.** [Serveur](roles/enterprise_nfs_server/tasks/main.yml), [template d’export](roles/enterprise_nfs_server/templates/enterprise.exports.j2), [clients](roles/enterprise_nfs_client/tasks/main.yml) et [carte](roles/enterprise_nfs_client/templates/enterprise.auto.j2).
- **Résultat et contrôle.** Sur infra01, `exportfs -s` fournit les deux clauses exactes. Sur chaque web, la lecture des deux catalogues réussit. La source et `ro` sont contrôlés, autofs est actif et activé.
- **Erreur fréquente.** Monter en `ro` côté client alors que le serveur exporte en `rw`, ou constater un fichier local laissé sous un montage absent.

## 8 · Archivage et restauration

- **Objectif et prérequis.** Conserver une archive stable du catalogue. Le serveur a déjà publié le fichier et dispose d’un répertoire d’archive différent de l’export.
- **Architecture et travail.** Le script construit l’archive dans le dossier cible avec un nom temporaire, prend un verrou et compare les octets avant le remplacement. Le timer lance le service journalisé.
- **Indices.** 1. Normaliser l’horodatage tar et en-tête gzip. 2. Distinguer `UPDATED` de `UNCHANGED`. 3. Restaurer un membre unique dans un fichier temporaire, vérifier son empreinte.
- **Documentation hors ligne.** `man tar`, `man systemd.timer`, `ansible-doc -t keyword changed_when`.
- **Correction.** [Rôle](roles/enterprise_backup/tasks/main.yml), [script](roles/enterprise_backup/files/backup.sh), [service](roles/enterprise_backup/templates/ex294-enterprise-backup.service.j2) et [timer](roles/enterprise_backup/templates/ex294-enterprise-backup.timer.j2).
- **Résultat et contrôle.** Le timer est activé et déclenche la bonne unité. `tar -tzf` liste un membre régulier, le [lecteur](checks/files/read_archive.py) vérifie aussi la fin de gzip et le SHA-256.
- **Erreur fréquente.** Une simple liste tar peut sembler correcte alors que le flux gzip a été tronqué.

## 9 · Rapports et rôle externe

- **Objectif et prérequis.** Rendre un inventaire matériel typé et le catalogue des services. Installer la notice depuis le tarball local approuvé.
- **Architecture et travail.** `setup` collecte la topologie distante. Le template assemble un dictionnaire et le sérialise. Un autre dictionnaire combine données d’inventaire et service du groupe.
- **Indices.** 1. Lire seulement les champs utiles de `ansible_facts`. 2. Vérifier `int` avant la conversion JSON. 3. Exercer le rôle installé avec un répertoire privé de test.
- **Documentation hors ligne.** `ansible-doc ansible.builtin.setup`, `ansible-doc -t filter ansible.builtin.to_nice_json`, `ansible-galaxy role install --help`.
- **Correction.** [Rôle des rapports](roles/enterprise_reports/tasks/main.yml), [matériel](roles/enterprise_reports/templates/hardware.json.j2), [services](roles/enterprise_reports/templates/services.json.j2) et [installation hors ligne](install-content.sh).
- **Résultat et contrôle.** Le JSON correspond à `uname`, à la mémoire de `/proc/meminfo` et au nombre de CPU. La notice issue du rôle apparaît au bon endroit, avec le mode 0600. Vérifiez individuellement chaque service déclaré.
- **Erreur fréquente.** Lire `uname` sur le contrôleur ou comparer un catalogue statique sans sonder les services.

## 10 · Validation et reconstruction

- **Objectif et prérequis.** Distinguer contrôle d’état, convergence, persistance et reconstruction. Préparer une copie de confiance, les références privées et les snapshots.
- **Architecture et travail.** Exécuter le vérificateur indépendamment, rejouer sans filtre, essayer une dérive autorisée, observer les boot IDs puis reconstruire.
- **Indices.** 1. Relever les hôtes et compteurs. 2. Déclencher une dérive sur un livrable non critique. 3. Conserver les preuves en dehors des snapshots.
- **Documentation hors ligne.** `ansible-playbook --help`, `systemctl --help`, `man systemd.special`.
- **Correction.** [Vérificateur](verify.yml), [sondes natives](checks/files/verify_node.py) et [protocole](validation.md). Le vérificateur ne lit aucun résultat enregistré du play de déploiement.
- **Résultat et contrôle.** Vérificateur vert, trois récapitulatifs sans changement au second passage, boot IDs renouvelés lors du contrôle de persistance et même contrat après restauration du snapshot.
- **Erreur fréquente.** Prendre trois récapitulatifs verts pour une preuve lorsque le play a sauté des tâches ou que le point de départ contenait déjà tous les fichiers.

## Exercice final · Repartir d’un répertoire presque vide

L’opérateur donne seulement les trois adresses attestées, le venv ou EE approuvé, la clé publique, les ressources Galaxy, le dépôt signé et le contrat réseau. Gardez le disque désactivé si l’opérateur ne remet pas de réservation. Construisez votre architecture propre pour un second environnement nommé `atelier`, avec deux titres distincts, un export limité et un catalogue cohérent. Livrez les sources et une fiche de rejeu utilisable dans une autre copie.

1. Dessinez les flux et identifiez les ressources à fournir au contrôleur et sur les VM.
2. Choisissez quelles données appartiennent aux groupes, aux hôtes ou à la séance. Prouvez votre hypothèse sur un rendu sans SSH.
3. Déployez et consignez les mesures indépendantes, une dérive réparée et un rejeu stable. Préparez les entrées de reconstruction.

Si vous bloquez, revenez à la mesure attendue dans une seule couche, puis à l’aide hors ligne de l’étape correspondante. Consultez le [corrigé intégré](site.yml) après avoir comparé votre premier plan de déploiement avec le [protocole](validation.md).
