# Objectifs publics et traçabilité

Référentiel consulté le 2 décembre 2026. **HIGH** désigne une compétence à reproduire seul, **MEDIUM** une compétence à mettre en œuvre avec la documentation locale, **LOW** un approfondissement professionnel. Les priorités sont pédagogiques. Red Hat ne fournit pas de pondération publique par objectif.

**Fourni** signifie qu’un exercice et une méthode de vérification figurent dans ce dépôt. La colonne statut décrit les livrables pédagogiques. Dans chaque projet, l’exercice S du [modèle pédagogique](docs/pedagogy.md) demande de reconstruire une solution ou une procédure d’observation avec une preuve d’état. Le [journal de validation](docs/validation.md) recense les preuves exécutées en local et les contrôles à exécuter sur VM. Les intitulés ci-dessous sont reformulés en français. Les [barèmes des examens blancs](exams/README.md) réutilisent les identifiants stables de la matrice.

Les [scénarios D du lot 3](docs/scenarios.md) ajoutent des déploiements autonomes et leurs vérificateurs. Leur disponibilité est distincte du résultat des essais sous WSL et de la validation des VM RHEL 10, consignés dans le journal.

Les exercices R des projets 22 et 23 ajoutent des preuves par runtime. Le statut `Fourni` concerne l’exercice. La construction OCI, l’ouverture du Dev Container et le déploiement sur VM ont chacun leur niveau de preuve dans le [journal](docs/validation.md).

Les [rubriques des huit examens](exams/README.md) relient les sous-critères pondérés aux objectifs et aux projets de révision. La [couverture des examens](EXAM-COVERAGE.md) associe chaque objectif à une tâche et à ses preuves. L’[audit de correction](docs/grader-audit.md) distingue l’état observable, le reboot attesté et la reconstruction par les livrables.

Le [guide hors ligne](docs/offline.md) fournit dix recherches chronométrées, des corrections séparées et les conditions de pratique pour une simulation. Les ressources autorisées lors d’une session EX294 sont déterminées par les consignes officielles.

La [synthèse du parc entreprise](projects/24-enterprise-infrastructure/solution/enterprise/synthese.md) relie les compétences d’inventaire, d’administration et de gestion de contenu à un exercice intégré. Sa portabilité locale et ses preuves RHEL sont consignées séparément.

## EX294

Les lignes RHCSA couvrent les familles de prérequis mentionnées sur la page EX294. Le détail des tâches EX200 figure ensuite. Les lignes REBOOT et REPLAY reprennent les conditions publiques d’évaluation. Pour Navigator, le candidat construit l’inventaire statique puis vérifie, explore et utilise cet inventaire dans le runtime sélectionné.

| ID stable | Compétence | Priorité | Prérequis | Projet et exercice | Commandes ou modules | Preuve indépendante | Maîtrise attendue | Réf. | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EX294-RHCSA-TOOLS | Outils essentiels Linux | HIGH | VM isolées | 01 A | shell, grep, chmod, man | archive et permissions conformes | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-RUN | Exploiter les systèmes en marche | HIGH | VM isolées | 01 D | systemctl, journalctl, ps | service, journal et processus vérifiés | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-STORAGE | Configurer le stockage local | HIGH | VM isolées | 01 E; 15 | lsblk, lvm | inventaire des disques et volume attendu | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-FS | Créer et configurer les FS | HIGH | VM isolées | 01 E; 15–16 | mkfs, findmnt, autofs | type et montage après reboot | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-DEPLOY | Déployer et maintenir les systèmes | HIGH | VM isolées | 01 B/F; 11, 17–18 | dnf, systemctl, chronyc | repos, timer et heure | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-USERS | Administrer comptes et groupes | HIGH | VM isolées | 01 H; 12 | id, getent, chage | UID, groupe, expiration | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-SEC | Administrer la sécurité | HIGH | VM isolées | 01 I; 03, 14 | ssh, restorecon, firewall-cmd | SSH vérifié, contexte et règle | Seul, documentation locale | [EX294] | Fourni |
| EX294-RHCSA-SHELL | Analyser un script simple | HIGH | VM isolées | 01 C | bash -n, test | sortie et codes sur entrées valides et invalides | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-INV | Lire et expliquer un inventaire | HIGH | 00 | 02 E1 | ansible-inventory | groupes et variables attendus | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-MODULE | Appeler un module | HIGH | 00, 02–03 | 04 A et E1 | ansible.builtin.stat, ansible.builtin.copy | contenu et mode lus, drapeaux de rejeu | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-VARS | Utiliser des variables | HIGH | 00, 02–03 | 04 E2; 05 A, E1 et E3 | vars, debug, -e, hostvars | titre HTTP et rapport conforme à l’inventaire ou au repli | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-FACTS | Exploiter des facts | HIGH | 00, 02–03 | 04 E3; 05 E2 et D | ansible.builtin.setup, register | version lue via setup et noyau confirmé par uname | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-LOOP | Écrire une boucle | HIGH | 00, 02–03 | 06 A et E1 | loop, loop_control | décompte par alias et une ressource par item applicable | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-COND | Écrire une condition | HIGH | 00, 02–03 | 04 E3; 06 E2 et E3 | when, defined, until | omission ciblée et échec d’attente après observation | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-PLAY | Définir un play | HIGH | 00, 02–03 | 04 E1; 10 | hosts, become | seuls les hôtes ciblés changent | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-FAIL | Traiter les échecs | HIGH | 00, 02–03 | 07 E1–E3 | block, rescue, assert | erreur reproduite et état récupéré | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-PLAYBOOK | Construire un playbook | HIGH | 00, 02–03 | 04 Défi | ansible-playbook | page et service conformes | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-CONFIG | Comprendre la recherche de configuration | HIGH | 00 | 02 E2 | ansible-config | fichier effectif et source des options | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-ROLE | Lire et appliquer un rôle | HIGH | 00, 02–03 | 19 E1 et S; 20 D | roles, include_role | rôle réutilisé avec deux jeux de variables | Seul, documentation locale | [EX294] | Fourni |
| EX294-CORE-DOC | Rechercher modules et commandes hors ligne | HIGH | 00 | 02 E3, 04 E1 et [défis hors ligne](docs/offline.md) | ansible-doc -l, -s et -t, ansible-config, man | FQCN, options, types et origine de configuration vérifiés | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONF-CORE | Créer et modifier ansible.cfg | HIGH | 00 | 02 E2 | ansible-config dump | inventaire et contrôles SSH attendus | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONF-NAV | Modifier ansible-navigator.yml | HIGH | 00 | 02 E3; 22 R1 | ansible-navigator settings, config, replay | configuration effective et résultat de l’artefact | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONF-INVENTORY | Créer un inventaire statique | HIGH | 00 | 02 E1 | ansible-inventory -i | parité INI/YAML | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONF-GROUP | Définir des groupes statiques | HIGH | 00 | 02 E1 | --graph, --list-hosts | intersection et exclusion correctes | Seul, documentation locale | [EX294] | Fourni |
| EX294-NODE-KEY | Créer et distribuer des clés SSH | HIGH | 00 | 03 E1 | ssh-keygen, ssh-copy-id | authentification par clé et confiance d’hôte | Seul, documentation locale | [EX294] | Fourni |
| EX294-NODE-BECOME | Configurer l’élévation | HIGH | 00 | 03 E2 | visudo, sudo, become | id -u vaut 0 avec become | Seul, documentation locale | [EX294] | Fourni |
| EX294-NODE-FILE | Déployer des fichiers | HIGH | 00, 02–03 | 04 E2; 09 | ansible.builtin.copy, stat | contenu et mode attendus | Seul, documentation locale | [EX294] | Fourni |
| EX294-RUN-TOOLS | Exécuter avec Navigator et ansible-playbook | HIGH | 00, 02–03 | 04 Défi; 22 R1 et R2 | ansible-navigator run, exec, ansible-playbook | sonde de runtime et contrôle des octets et des attributs de la cible | Seul, documentation locale | [EX294] | Fourni |
| EX294-RUN-FIND-MODULE | Découvrir et utiliser un module via Navigator | HIGH | 00 | 02 E3; 04 TP; 22 | ansible-navigator doc, collections | invocation valide et résultat vérifié | Seul, documentation locale | [EX294] | Fourni |
| EX294-RUN-INVENTORY | Examiner un inventaire et configurer Navigator | HIGH | 00 | 02 E3; 22 | ansible-navigator inventory, settings | groupes attendus et runtime confirmé | Seul, documentation locale | [EX294] | Fourni |
| EX294-GIT-CLONE | Cloner un dépôt | HIGH | 00 | 02 TP; 23 S et atelier Git | git clone | branche publiée et résultat reproduit dans le second clone | Seul, documentation locale | [EX294] | Fourni |
| EX294-GIT-ADD | Ajouter des fichiers au dépôt | HIGH | 00 | 02 TP; 23 S et E3 | git add, git diff --cached | diff indexé et SHA distant contrôlés | Seul, documentation locale | [EX294] | Fourni |
| EX294-VSCODE-PUSH | Écrire un playbook et le pousser depuis VS Code | MEDIUM | 00 | 02 TP; 23 | Source Control, git push | commit retrouvé dans un deuxième clone | Seul, documentation locale | [EX294] | Fourni |
| EX294-VSCODE-NAV | Configurer Navigator depuis VS Code | MEDIUM | 00 | 02 E3; 23 | terminal intégré, settings --effective | configuration effective lue | Seul, documentation locale | [EX294] | Fourni |
| EX294-VSCODE-CONTAINER | Exécuter depuis un conteneur de développement Ansible | MEDIUM | 00, 02–03 | 23 E2 et R1 | Dev Containers, ansible-navigator | UID, chemins, outils et exécution dans le workspace | Seul, documentation locale | [EX294] | Fourni |
| EX294-PLAY-MODULES | Travailler avec les modules courants | HIGH | 00, 02–03 | 04 E1–E2; 09 | ping, copy, dnf, service | connexion, contenu, paquet et service | Seul, documentation locale | [EX294] | Fourni |
| EX294-PLAY-RESULT | Capturer la sortie d’une commande | HIGH | 00, 02–03 | 05 E2 | command, register, stdout | sortie réutilisée et changed=0 | Seul, documentation locale | [EX294] | Fourni |
| EX294-PLAY-CONDITION | Piloter un play par conditions | HIGH | 00, 02–03 | 06 E2; 10 | when, tags | seul le sous-ensemble cible change | Seul, documentation locale | [EX294] | Fourni |
| EX294-PLAY-ERROR | Définir la gestion des erreurs | HIGH | 00, 02–03 | 07 E1–E3 | failed_when, block, rescue | branche d’échec et restauration observables | Seul, documentation locale | [EX294] | Fourni |
| EX294-PLAY-STATE | Atteindre un état système spécifié | HIGH | 00, 02–03 | 04 Défi; 13 D; 24 D | dnf, copy, service | HTTP, deuxième passage et reboot | Seul, documentation locale | [EX294] | Fourni |
| EX294-ROLE-CREATE | Créer et utiliser des rôles | HIGH | 00, 02–03 | 19 E1 | ansible-galaxy role init | rôle paramétré converge | Seul, documentation locale | [EX294] | Fourni |
| EX294-ROLE-INSTALL | Installer et invoquer un rôle | HIGH | 00, 02–03 | 20 E1 et D | ansible-galaxy role install | rôle local résolu et exécuté | Seul, documentation locale | [EX294] | Fourni |
| EX294-COLL-INSTALL | Installer et invoquer une collection | HIGH | 00, 02–03 | 20 E2 | ansible-galaxy collection install | version et FQCN confirmés | Seul, documentation locale | [EX294] | Fourni |
| EX294-COLL-CONTENT | Utiliser les rôles et modules d’une collection | HIGH | 00, 02–03 | 20 E3 et D | RHEL System Roles, ansible-doc | configuration et état réel vérifiés | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-PKG | Automatiser les paquets et dépôts | HIGH | 00, 02–03 | 04 TP; 11 D | dnf, yum_repository, rpm_key | paquet et dépôt avec GPG | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-SERVICE | Automatiser les services | HIGH | 00, 02–03 | 04 Défi; 08; 13 D; 18 D | service, systemd_service | service actif, activé et rendu HTTP | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-FIREWALL | Automatiser le pare-feu | HIGH | 00, 02–03 | 14 E1 et D | ansible.posix.firewalld | accès et règle permanente | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-FS | Automatiser les systèmes de fichiers | HIGH | 00, 02–03 | 15 D; 16 D | community.general.filesystem, ansible.posix.mount | sources, tailles, fstab, témoin et montage au boot | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-DEVICE | Automatiser les périphériques de stockage | HIGH | 00, 02–03 | 15 E1–E3 et D | parted, lvg, lvol | PV exact, composition du VG, tailles LV et comparaison des autres disques | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-FILES | Automatiser le contenu de fichiers | HIGH | 00, 02–03 | 04 E2; 09 D | copy, lineinfile, blockinfile | valeur, contexte et mode exacts | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-ARCHIVE | Automatiser l’archivage | HIGH | 00, 02–03 | 17 E1 et D | community.general.archive, unarchive | restauration et somme identique | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-SCHEDULE | Automatiser la planification | HIGH | 00, 02–03 | 17 E2 et D | cron, systemd_service | déclenchement réel | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-SECURITY | Automatiser la sécurité | HIGH | 00, 02–03 | 12 D; 14 D; 20 D | authorized_key, semanage, restorecon | contexte, port, booléen et accès | Seul, documentation locale | [EX294] | Fourni |
| EX294-ADM-USERS | Automatiser utilisateurs et groupes | HIGH | 00 | 03 TP; 12 D | ansible.builtin.user, group | getent, id et sudo | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONTENT-TEMPLATE | Produire une configuration à partir d’un template | HIGH | 00, 02–03 | 09 E2 et D; 13 D | ansible.builtin.template | configuration variable, syntaxe native valide | Seul, documentation locale | [EX294] | Fourni |
| EX294-CONTENT-VAULT | Protéger les données utilisées par un playbook | HIGH | 00, 02–03 | 21 E1–E3; 12 D | ansible-vault, --vault-id, no_log | exécution avec secret chiffré et logs propres | Seul, documentation locale | [EX294] | Fourni |
| EX294-REBOOT | Faire persister l’état demandé | HIGH | 00, 02–03 | 04 Défi, 13–18 D, 24 D et examens | reboot, boot_id, systemctl, findmnt | nouvel ID de boot pour chaque VM et contrôle après reboot | Seul, documentation locale | [EX294] | Fourni |
| EX294-REPLAY | Reconstruire sur une base fraîche | HIGH | 00, 02–03 | 04 Défi, 24 D et examens | relevé opérateur, snapshot, playbooks | base attestée et comparaison des résultats de la soumission scellée | Seul, documentation locale | [EX294] | Fourni |

## EX200 RHEL 10

Les preuves de cette section sont celles du [diagnostic RHCSA][diag]. Le contrôle automatisé vérifie une partie des résultats. Les opérations de console et transitions d’état sont consignées avec les preuves avant et après.

| ID stable | Compétence | Priorité | Prérequis | Projet et exercice | Commandes ou modules | Preuve indépendante | Maîtrise attendue | Réf. | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EX200-TOOLS-01 | Utiliser le shell et ses arguments | HIGH | 00 et console | 01 [station A][diag] | `bash, printf` | texte exact produit | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-02 | Rediriger stdin, stdout et stderr | HIGH | 00 et console | 01 [station A][diag] | `redirections, pipe` | fichiers et erreurs séparés | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-03 | Filtrer du texte avec des expressions régulières | HIGH | 00 et console | 01 [station A][diag] | `grep -E` | lignes attendues isolées | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-04 | Accéder à une machine par SSH | HIGH | 00 et console | 01 [station A][diag] | `ssh` | commande sur la bonne VM | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-05 | Se connecter et changer d’utilisateur en mode multi-user | HIGH | 00 et console | 01 [station A][diag] | `su -, id` | identité et session confirmées | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-06 | Archiver et compresser | HIGH | 00 et console | 01 [station A][diag] | `tar, gzip, bzip2` | extraction et cmp | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-07 | Créer et éditer du texte | HIGH | 00 et console | 01 [station A][diag] | `vi, printf` | contenu exact | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-08 | Créer, supprimer, copier et déplacer des fichiers | HIGH | 00 et console | 01 [station A][diag] | `mkdir, cp, mv, rm` | arborescence finale | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-09 | Créer liens physiques et symboliques | HIGH | 00 et console | 01 [station A][diag] | `ln, stat, readlink` | inodes et cible attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-10 | Gérer les modes ugo/rwx | HIGH | 00 et console | 01 [station A][diag] | `chmod, stat` | mode et accès conformes | Seul, état vérifiable | [EX200] | Fourni |
| EX200-TOOLS-11 | Chercher dans la documentation système | HIGH | 00 et console | 01 [station A][diag] | `man, info, /usr/share/doc` | options citées puis démontrées | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SOFT-01 | Configurer l’accès aux dépôts RPM | HIGH | 00 et console | 01 [station B][diag] | `dnf repolist, rpmkeys` | dépôt disponible et signature vérifiée | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SOFT-02 | Installer et retirer des RPM | HIGH | 00 et console | 01 [station B][diag] | `dnf, rpm` | états installé puis retiré | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SOFT-03 | Configurer un dépôt Flatpak | MEDIUM | 00 et console | 01 [station B][diag] | `flatpak remote-add` | origine utilisateur visible | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SOFT-04 | Installer et retirer une application Flatpak | MEDIUM | 00 et console | 01 [station B][diag] | `flatpak install, uninstall` | présence puis retrait | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SHELL-01 | Écrire une condition shell | HIGH | 00 et console | 01 [station C][diag] | `if, test` | codes avec et sans argument | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SHELL-02 | Écrire une boucle shell | HIGH | 00 et console | 01 [station C][diag] | `for, read` | toutes les entrées traitées | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SHELL-03 | Traiter les arguments d’un script | HIGH | 00 et console | 01 [station C][diag] | `$1, $2, $#` | sortie et code prédictibles | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SHELL-04 | Traiter la sortie d’une commande | HIGH | 00 et console | 01 [station C][diag] | `$(...), pipe` | résultat exact sur fichier témoin | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-01 | Démarrer, redémarrer et arrêter proprement | HIGH | 00 et console | 01 [station D][diag] | `systemctl, boot_id` | retour après reboot et arrêt confirmé | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-02 | Démarrer dans une cible choisie | HIGH | 00 et console | 01 [station D][diag] | `GRUB, systemctl` | cible sélectionnée active | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-03 | Interrompre le démarrage pour récupérer un accès | HIGH | 00 et console | 01 [station D][diag] | `console GRUB, rd.break` | accès de secours et boot normal | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-04 | Identifier et terminer un processus gourmand | HIGH | 00 et console | 01 [station D][diag] | `ps, top, kill` | PID témoin absent | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-05 | Modifier la priorité d’un processus | HIGH | 00 et console | 01 [station D][diag] | `nice, renice, ps` | NI attendu | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-06 | Gérer des profils de réglage | HIGH | 00 et console | 01 [station D][diag] | `tuned-adm` | profil actif | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-07 | Interpréter logs et journaux | HIGH | 00 et console | 01 [station D][diag] | `journalctl, logger` | événement et unité retrouvés | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-08 | Préserver le journal système | HIGH | 00 et console | 01 [station D][diag] | `journald.conf, journalctl` | événement retrouvé après reboot | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-09 | Démarrer, arrêter et examiner un service réseau | HIGH | 00 et console | 01 [station D][diag] | `systemctl, ss` | port et état attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-RUN-10 | Transférer un fichier de manière sécurisée | HIGH | 00 et console | 01 [station D][diag] | `scp, sha256sum` | empreintes égales | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-01 | Lister, créer et supprimer des partitions GPT | HIGH | 00 et console | 01 [station E][diag] | `parted, lsblk` | table et partitions attendues | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-02 | Créer et retirer un PV | HIGH | 00 et console | 01 [station E][diag] | `pvcreate, pvremove, pvs` | présence puis absence du PV | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-03 | Affecter un PV à un VG | HIGH | 00 et console | 01 [station E][diag] | `vgcreate, vgextend, pvs` | VG et membres attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-04 | Créer et supprimer un LV | HIGH | 00 et console | 01 [station E][diag] | `lvcreate, lvremove, lvs` | état réel du LV | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-05 | Monter au boot via UUID ou label | HIGH | 00 et console | 01 [station E][diag] | `blkid, fstab, findmnt` | source et cible après redémarrage | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DISK-06 | Ajouter sans perte des partitions, LV et swap | HIGH | 00 et console | 01 [station E][diag] | `lsblk, lvcreate, swapon` | données témoins et swap actif | Seul, état vérifiable | [EX200] | Fourni |
| EX200-FS-01 | Créer, monter et démonter VFAT, ext4 et XFS | HIGH | 00 et console | 01 [station E][diag] | `mkfs, mount, umount` | type et lecture/écriture | Seul, état vérifiable | [EX200] | Fourni |
| EX200-FS-02 | Monter et démonter NFS | HIGH | 00 et console | 01 [station E][diag] | `mount -t nfs, findmnt` | accès serveur/client et retrait | Seul, état vérifiable | [EX200] | Fourni |
| EX200-FS-03 | Configurer autofs | HIGH | 00 et console | 01 [station E][diag] | `auto.master, systemctl` | montage à la première lecture | Seul, état vérifiable | [EX200] | Fourni |
| EX200-FS-04 | Étendre un LV | HIGH | 00 et console | 01 [station E][diag] | `lvextend, xfs_growfs` | taille augmentée et données intactes | Seul, état vérifiable | [EX200] | Fourni |
| EX200-FS-05 | Résoudre un problème de permissions | HIGH | 00 et console | 01 [station E][diag] | `namei, stat, chmod` | utilisateur autorisé peut lire | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-01 | Planifier avec at, cron et systemd | HIGH | 00 et console | 01 [station F][diag] | `at, crontab, systemctl` | preuves d’exécution des trois | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-02 | Piloter un service et l’activer au boot | HIGH | 00 et console | 01 [station F][diag] | `systemctl` | actif après reboot | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-03 | Définir la cible de démarrage | HIGH | 00 et console | 01 [station F][diag] | `systemctl set-default` | cible par défaut et active | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-04 | Configurer un client de temps | HIGH | 00 et console | 01 [station F][diag] | `chrony, chronyc` | source approuvée et synchronisation | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-05 | Installer ou mettre à jour depuis les sources prévues | HIGH | 00 et console | 01 [station B/F][diag] | `dnf, subscription-manager` | historique et NVR prévus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-DEPLOY-06 | Modifier le chargeur d’amorçage | HIGH | 00 et console | 01 [station F][diag] | `grubby` | argument présent et retrait après reboot | Seul, état vérifiable | [EX200] | Fourni |
| EX200-NET-01 | Configurer adresses IPv4 et IPv6 | HIGH | 00 et console | 01 [station G][diag] | `nmcli, ip` | deux familles et connexions vérifiées | Seul, état vérifiable | [EX200] | Fourni |
| EX200-NET-02 | Configurer la résolution de noms | HIGH | 00 et console | 01 [station G][diag] | `getent, /etc/hosts` | résolution exacte | Seul, état vérifiable | [EX200] | Fourni |
| EX200-NET-03 | Activer un service réseau au démarrage | HIGH | 00 et console | 01 [station G][diag] | `systemctl, ss` | service actif et port après reboot | Seul, état vérifiable | [EX200] | Fourni |
| EX200-NET-04 | Restreindre un accès réseau | HIGH | 00 et console | 01 [station G][diag] | `firewall-cmd` | différence observée depuis un client | Seul, état vérifiable | [EX200] | Fourni |
| EX200-USER-01 | Créer, modifier et retirer des utilisateurs | HIGH | 00 et console | 01 [station H][diag] | `useradd, usermod, userdel` | présence puis absence de l’identité | Seul, état vérifiable | [EX200] | Fourni |
| EX200-USER-02 | Changer les mots de passe et leur expiration | HIGH | 00 et console | 01 [station H][diag] | `passwd, chage` | état et expiration attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-USER-03 | Gérer groupes et adhésions | HIGH | 00 et console | 01 [station H][diag] | `groupadd, groupmod, id` | GID et adhésion attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-USER-04 | Configurer des privilèges | HIGH | 00 et console | 01 [station H][diag] | `visudo, sudo -l` | commande autorisée contrôlée | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-01 | Configurer firewalld | HIGH | 00 et console | 01 [station I][diag] | `firewall-cmd` | règle runtime et permanente | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-02 | Configurer les permissions par défaut | HIGH | 00 et console | 01 [station I][diag] | `umask, stat` | mode effectif d’un nouveau fichier | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-03 | Configurer l’authentification SSH par clé | HIGH | 00 et console | 01 [station I][diag] | `ssh-copy-id, ssh` | connexion BatchMode réussie | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-04 | Passer entre enforcing et permissif | HIGH | 00 et console | 01 [station I][diag] | `getenforce, setenforce` | retour confirmé à enforcing | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-05 | Identifier les contextes fichiers et processus | HIGH | 00 et console | 01 [station I][diag] | `ls -Z, ps -Z` | types attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-06 | Restaurer un contexte par défaut | HIGH | 00 et console | 01 [station I][diag] | `restorecon, matchpathcon` | contexte validé | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-07 | Gérer un label de port SELinux | HIGH | 00 et console | 01 [station I][diag] | `semanage port` | type et port attendus | Seul, état vérifiable | [EX200] | Fourni |
| EX200-SEC-08 | Gérer des booléens SELinux | HIGH | 00 et console | 01 [station I][diag] | `getsebool, setsebool` | valeur observée et retour à l’état initial | Seul, état vérifiable | [EX200] | Fourni |

## Références

[EX294]: https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux
[EX200]: https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam
[diag]: projects/01-rhcsa-assessment/03-independent-exercises.md
