# Lot 9 · Validation sur les VM RHEL 10

Base revue du lot 8 · `c5cdf43fbbf7fe3042b316189e426c9c4652d114`. Le journal de [validation locale](validation.md) conserve les preuves des lots précédents. Les mesures de ce document datent du 5 décembre 2026. Aucune exécution sur RHEL 10 n’est encore attestée.

## 9A · Préparer le parc

| Mesure | Constat |
| --- | --- |
| Hôte Windows | Windows 11 Famille, Intel Core i5-12500H, 12 cœurs et 16 processeurs logiques, 15,73 Gio de RAM physique. RAM disponible mesurée entre 0,67 et 3,02 Gio. |
| Virtualisation | VirtualBox 7.2.0 installé. Le rapport VirtualBox indique que la virtualisation matérielle et la pagination imbriquée sont prises en charge. Windows détecte un hyperviseur actif et WSL 2 fonctionne. Le démarrage d’un invité RHEL reste à observer. |
| Stockage | C: offre environ 114 Gio libres sur 475 Gio avant la préparation. Les six VDI sont dynamiques. Relever à nouveau l’espace sur C: avant de cumuler ISO, dépôt RPM et snapshots. |
| Réseau Windows | Le réseau host-only existant porte `192.168.56.1/24`, avec DHCP désactivé. Windows sélectionne cette interface pour les quatre adresses. Les autres interfaces VirtualBox observées sont sur `192.168.225.0/24` et en link-local. Aucune collision de route n’a été observée pour le réseau d’exercice pendant ce relevé. |
| Réseau WSL | Ubuntu 24.04.3 LTS x86_64 sous WSL 2. Source `172.24.36.116/20` et route vers les quatre IP via `172.24.32.1`. Les quatre connexions TCP/22 ont expiré depuis Windows et WSL avant l’installation des VM. Le chemin WSL devra être retesté après le démarrage de SSH. |
| VM | Quatre VM vides enregistrées sous `VirtualBox VMs/EX294-RHEL10`, toutes éteintes. NAT en première carte et réseau host-only en deuxième carte. VirtualBox a émis un avertissement lors de l’association de l’interface. La configuration relue indique `hostonly` sur la deuxième carte. Le trajet sur les invités reste à prouver. |

| VM | IP privée à configurer dans RHEL | vCPU / RAM | SATA |
| --- | --- | --- | --- |
| `control` | `192.168.56.10` | 2 / 4 Gio | Système 30 Gio, lecteur DVD vide |
| `web01` | `192.168.56.11` | 2 / 2 Gio | Système 20 Gio, lecteur DVD vide |
| `web02` | `192.168.56.12` | 2 / 2 Gio | Système 20 Gio, lecteur DVD vide |
| `infra01` | `192.168.56.13` | 2 / 3 Gio | Système 25 Gio sur le port 0. Deux VDI de 8 Gio sur les ports 2 et 3, distincts et de type normal. Lecteur DVD vide sur le port 1. |

Le DVD RHEL 10 x86_64 est en attente. L’opérateur télécharge le DVD et compare le SHA-256 annoncé par Red Hat à celui du fichier local. Ce média fournit à Anaconda une source de paquets locale. Les identifiants d’accès Red Hat restent dans le portail ou la console. [Téléchargement Red Hat](https://developers.redhat.com/products/rhel/download) · [Installation RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/interactively_installing_rhel_from_installation_media/index)

1. Libérer de la mémoire, puis relever la disponibilité avant de démarrer. Installer une VM à la fois. Commencer par `control`, qui demande 4 Gio. Les quatre configurations totalisent 11 Gio de RAM invitée.
2. Attacher le DVD vérifié au lecteur de `control` et ouvrir sa console VirtualBox. Dans Anaconda, choisir l’installation minimale, le disque système de 30 Gio et le compte administrateur local `labadmin`. Configurer le mot de passe dans Anaconda. Démarrer ensuite depuis le disque système.
3. Répéter pour `web01`, `web02` puis `infra01`. Sur infra01, sélectionner uniquement le VDI système de 25 Gio. Conserver les deux VDI de 8 Gio intacts.
4. Appliquer le [projet 00](../projects/00-lab-environment/02-guided-lab.md) depuis chaque console. Recouper le MAC de chaque carte avant de configurer le profil privé et la zone `internal`. Le NAT sert à préparer les dépendances. Les travaux inter-VM passent par le réseau privé.

## 9B · Attester les VM et les snapshots

Pour chacune des quatre VM, relever à la console `cat /etc/redhat-release`, `uname -m`, `rpm -q python3 python3-dnf python3-libselinux`, `ip -br addr`, `ip route` et l’accès sudo du compte opérateur avec `sudo -l`. Appliquer ensuite le [contrôle du projet 00](../projects/00-lab-environment/tests/check-node.sh). Relever `firewall-cmd --get-active-zones`, puis la correspondance de la carte privée et de la zone `internal`. Comparer les empreintes Ed25519 relevées avec `sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` à celles présentées en SSH. Noter la disponibilité physique de la console, la version mineure des quatre systèmes et les commandes exécutées.

Sur infra01, comparer `lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL` et les liens `/dev/disk/by-id` avec les trois attachements VirtualBox. Mettre de côté la référence du disque système, puis identifier chacun des deux VDI d’exercice et son port. Conserver les UUID des VDI, les liens invités, le relevé de signatures en lecture seule et la preuve d’absence de montage. Obtenir `00-clean` après l’attestation de la base et `03-ready` après le bootstrap SSH. L’opérateur relève les UUID des snapshots et vérifie sur un clone leur couverture des deux VDI d’exercice en plus du VDI système. Avant une restauration, recouper VM, snapshot, contrôleur SATA et VDI. Refaire le relevé après la restauration et comparer le second VDI, qui reste exclu des écritures LVM.

État de la phase · **BLOCKED**. Les VDI sont préparés. Le noyau RHEL, les identités, les empreintes, les bindings, les accès et les snapshots n’ont pas été attestés.

## 9C · Fournir les dépendances RPM et Python hors ligne

1. Relever la version mineure, l’architecture et les dépôts autorisés du contrôleur RHEL enregistré et du snapshot cible. Préparer la fermeture RPM avec le [protocole signé du lot 5](offline-rhel10.md). Garder les signatures Red Hat des RPM, signer `repomd.xml` et archiver les empreintes approuvées des deux sources de clés. Conserver les artefacts et références hors Git.
2. Adapter le bundle aux [entrées du projet 11](../projects/11-packages-repositories/02-guided-lab.md) et du [parc entreprise](../projects/24-enterprise-infrastructure/solution/enterprise/operator.example.yml). Les deux déclarations exigent `gpgcheck=1`, `repo_gpgcheck=1` et un échec si le dépôt est inaccessible. Vérifier la clé de signature des RPM et le fichier de clé des métadonnées avant l’installation.
3. Sur un clone du snapshot, conserver l’état RPM de départ et isoler le NAT en gardant la console et le réseau privé. Confirmer l’absence du paquet témoin. Exécuter une transaction DNF réelle avec les autres dépôts désactivés. Conserver origine, sortie, NEVRA et résultat indépendant. Contrôler aussi le refus d’une métadonnée altérée dans une copie jetable du dépôt et retester le dépôt sain.
4. Installer `rhel-system-roles` sur `control` depuis les sources approuvées. Consigner le NEVRA et les README réellement livrés par `rpm -ql rhel-system-roles`. Résoudre le rôle dans Core natif, Navigator natif et l’EE, en montant la collection RHEL en lecture seule dans l’EE. Utiliser `ansible-playbook -i localhost, --syntax-check checks/rhel-role.yml` depuis le workspace entreprise.
5. Le vérificateur de bundle compare la plateforme complète, dont la distribution, la libc et Python. Pour le contrôleur RHEL, recréer un bundle depuis un RHEL de préparation compatible avec `scripts/prepare-offline.sh` et la [procédure hors ligne](offline.md). Transférer le bundle et son empreinte attestée, installer en destination neuve sans accès Internet et relever `python -m pip check`, Core, Navigator et les versions Galaxy effectives.

État de la phase · **BLOCKED**. Le contrôleur RHEL, le snapshot cible et les RPM signés ne sont pas encore disponibles.

## 9D · Matrice des 25 projets

Le répertoire de chaque ligne est lié dans la première colonne. Les chemins de déploiement et de contrôle sont relatifs à ce répertoire. Les fichiers ci-dessous définissent le plan de séance. Pour chaque projet et variante, créer une fiche d’observation avec les champs du [reçu](#reçu-par-scénario). Pour les lignes **BLOCKED**, SHA d’exécution, snapshot, système, runtime, commandes, hôtes administrés et résultats sont encore non renseignés. Les niveaux de preuve WSL et OCI figurent dans [validation.md](validation.md).

| Projet | Base prévue et cibles | Déploiement ou scénario | Vérification indépendante et variante | Déploiement RHEL |
| --- | --- | --- | --- | --- |
| [00](../projects/00-lab-environment/README.md) | Installation minimale · 4 consoles | `solution/prepare-node.sh ALIAS` | `tests/check-node.sh ALIAS`, routes, SSH et couverture des VDI par snapshot | BLOCKED |
| [01](../projects/01-rhcsa-assessment/README.md) | Clone du snapshot de station · infra01 | Stations RHCSA et `solution/report.sh` | `tests/check-state.sh` et fiche des stations manuelles, restauration du clone | BLOCKED |
| [02](../projects/02-ansible-configuration/README.md) | 00-clean · control et parc en lecture | `solution/playbook.yml`, inventaires YAML et INI | `tests/check-inventory.sh`, réglages effectifs et sélection | BLOCKED |
| [03](../projects/03-ssh-bootstrap/README.md) | 00-clean · managed | `solution/bootstrap.yml` | `tests/verify.yml`, SSH, sudo positif et conservations d’accès. Création de 03-ready | BLOCKED |
| [04](../projects/04-yaml-first-playbooks/README.md) | 03-ready · webservers | `solution/site.yml` | `tests/verify.yml` et `tests/check-idempotence.sh`, rejeu après dérive | BLOCKED |
| [05](../projects/05-variables-facts/README.md) | 03-ready · managed | `solution/site.yml` et `solution/hardware.yml` | `tests/verify.yml` et `tests/hardware.yml`, facts et données de repli | BLOCKED |
| [06](../projects/06-loops-conditionals/README.md) | 03-ready · managed | `solution/site.yml` | `tests/verify.yml`, sélection et cas de retry contrôlé | BLOCKED |
| [07](../projects/07-error-handling/README.md) | 03-ready · périmètre du scénario | `solution/site.yml` | `tests/verify.yml`, passage normal, reprise et propagation d’une panne étrangère | BLOCKED |
| [08](../projects/08-handlers-services/README.md) | 03-ready · webservers | `solution/site.yml` | `tests/verify.yml`, notification sur modification et rejeu silencieux | BLOCKED |
| [09](../projects/09-files-jinja2/README.md) | 03-ready · cibles des deux plays | `solution/site.yml` et `solution/hosts.yml` | `tests/verify.yml` et `tests/hosts.yml`, contenu et entrées externes préservées | BLOCKED |
| [10](../projects/10-playbook-reuse/README.md) | 03-ready · managed | `solution/site.yml`, variantes de réutilisation | `tests/verify.yml`, portée des blocs sélectionnés | BLOCKED |
| [11](../projects/11-packages-repositories/README.md) | 03-ready sans tree · infra01 puis managed | `solution/site.yml` et `solution/deployment.yml` | `tests/verify.yml` et `tests/deployment.yml`, transaction signée, dépôt absent et paquet absent | BLOCKED |
| [12](../projects/12-users-groups/README.md) | 03-ready · managed | `solution/site.yml` et `solution/deployment.yml` | `tests/verify.yml`, `tests/deployment.yml` et `tests/preserve-membership.yml` | BLOCKED |
| [13](../projects/13-web-systemd/README.md) | 03-ready · webservers | `solution/site.yml` et scénario D | `tests/verify.yml`, URI par VHost, systemd et persistance | BLOCKED |
| [14](../projects/14-firewalld-selinux/README.md) | 03-ready · webservers et pair privé | `solution/site.yml` et scénario D | `tests/verify.yml` et `tests/deployment.yml`, zones, SELinux, trajet autorisé et refusé | BLOCKED |
| [15](../projects/15-storage-lvm/README.md) | Clone dédié de 03-ready · infra01 et réserve attestée | `solution/site.yml` et `solution/deployment.yml` | `tests/verify.yml` et `tests/extension.yml`, cas négatifs, extents, FS, swap et disques exclus | BLOCKED |
| [16](../projects/16-nfs-network/README.md) | 03-ready · infra01 puis webservers | `solution/site.yml` et scénario D | `tests/verify.yml`, clients exacts, export ro, fstab et autofs | BLOCKED |
| [17](../projects/17-backup-scheduling/README.md) | 03-ready · infra01 | `solution/site.yml` et `solution/archive.yml` | `tests/verify.yml` et `tests/archive.yml`, timer, archive et restauration | BLOCKED |
| [18](../projects/18-system-baseline/README.md) | 03-ready · managed | `solution/site.yml` et profils D | `tests/verify.yml`, déclarations persistantes et état noyau après reboot | BLOCKED |
| [19](../projects/19-custom-roles/README.md) | 03-ready · managed | `solution/site.yml`, variantes de données | `tests/verify.yml`, contenu du rôle réellement résolu | BLOCKED |
| [20](../projects/20-collections-system-roles/README.md) | 03-ready · control et managed | `solution/site.yml` et `solution/system-roles.yml` | `tests/verify.yml` et `tests/system-roles.yml`, archive Galaxy et variantes timesync/SELinux | BLOCKED |
| [21](../projects/21-ansible-vault/README.md) | 03-ready · infra01 | `solution/site.yml` avec Vault de séance | `tests/verify.yml`, référence séparée, confidentialité et rotation | BLOCKED |
| [22](../projects/22-navigator-ee/README.md) | 03-ready · control et webservers | `solution/site.yml` et `solution/run-remote.sh` | `tests/verify.yml` et `tests/remote.yml`, image attestée et accès SSH | BLOCKED |
| [23](../projects/23-git-vscode/README.md) | Contrôleur de séance · clone isolé et parc | `solution/git-lab.sh` puis `solution/site.yml` | `tests/verify.yml`, deux clones au même SHA et observation graphique | BLOCKED |
| [24](../projects/24-enterprise-infrastructure/README.md) | 03-ready · managed, avec ou sans réserve | `solution/site.yml`, ateliers web/réseau puis `solution/enterprise/site.yml` | Vérificateurs des ateliers, `tests/verify.yml` et `solution/enterprise/verify.yml` depuis une copie de confiance | BLOCKED |

### Reçu par scénario

Enregistrer une fiche pour chaque combinaison projet, variante et runtime. Le dossier privé se situe hors des snapshots et de Git. Une synthèse publiable contient les états, les SHA de source et les codes de retour utiles. Les mots de passe, clés privées, fichiers opérateur et sorties sensibles restent hors de l’export.

| Champ | Mesure à inscrire |
| --- | --- |
| Révision et point de départ | SHA complet du dépôt et de l’export si utilisé. Nom, UUID du snapshot de chaque VM et heure de la restauration. Noms et UUID des VDI autorisés. |
| Système et runtime | OS mineur et architecture sur chaque cible. Versions Core, Navigator, Python, collections et identifiant d’EE le cas échéant. Fichier Ansible actif. |
| Commande et cible | Commande effective sans valeur secrète, résultats de `--list-hosts` et des marqueurs, puis hôtes figurant aux récapitulatifs. |
| Premier passage | Codes de retour et compteurs par hôte, résultats attendus et écarts observés. |
| Vérificateur indépendant | Commande, code de retour et propriétés observées depuis une copie de confiance. |
| Second passage | Mêmes entrées et mêmes cibles, nombre de changements, d’échecs, d’hôtes injoignables et de reprises. |
| Dérive | Mutation de séance, signal du vérificateur avant correction puis résultat de réparation. Marquer sans objet uniquement si le scénario ne prévoit pas de dérive. |
| Persistance et reconstruction | Ancien et nouveau boot ID par hôte, résultat des sondes avant tout rejeu, puis avec reconstruction sur le point initial propre lorsque prévu. |
| Écarts et état | Nature de l’écart, correctif, première preuve corrigée, état final et raison précise d’un éventuel blocage. |

Pour le stockage, utiliser des clones jetables séparés pour la réserve valide, son absence, l’identité discordante, le disque occupé et les extents insuffisants. Relever avant et après le disque système et le VDI d’exercice exclu. Vérifier les tailles LV, les géométries XFS et ext4, les origines de montage, le swap, le fichier témoin et un agrandissement sur le même FS. En cas de disque occupé ou d’identité inattendue, conserver la preuve du refus et l’état inchangé.

## 9E · Runtimes et VS Code

Exécuter le même scénario distant des projets 22 ou 24 avec Core, Navigator natif et Navigator dans l’EE attesté. Consigner par runtime la configuration active, les collections réellement résolues, l’agent dédié, le refus sur une mauvaise clé d’hôte, les chemins montés, l’accès SSH et la délégation sudo. Depuis VS Code, observer la réouverture effective du Dev Container, les extensions Ansible et Python et leurs diagnostics, puis le cycle Git dans Aurore. Le reçu conserve une preuve graphique distincte des sorties CLI.

État de la phase · **BLOCKED** pour les preuves distantes et graphiques. Les exécutions locales et la validation OCI du lot 8 sont dans le [journal](validation.md).

## 9F · Les huit examens blancs

Pour chaque ligne, l’opérateur prépare le snapshot exact, exécute le corrigé, recueille les [trois phases du correcteur](grader.md), réalise les revues, vérifie le rejeu, redémarre sans réparation préalable et reconstruit avec les seules ressources autorisées. Conserver rapport de notation, motifs d’écarts et preuves privées. Rechercher la cause côté énoncé, solution, correcteur ou laboratoire si le total est inférieur à 300/300 après preuve complète. Chronométrer séparément une séance humaine si une preuve de faisabilité en quatre heures est recherchée.

| Sujet | Départ et particularité | Rapport RHEL |
| --- | --- | --- |
| [01](../exams/exam-01/README.md) | 03-ready, dossier marqueur absent et RPM approuvés | BLOCKED |
| [02](../exams/exam-02/README.md) | 03-ready, groupes et politique absents, web sur internal | BLOCKED |
| [03](../exams/exam-03/README.md) | 03-ready, VDI secondaire vide attesté | BLOCKED |
| [04](../exams/exam-04/README.md) | 03-ready, Vault et archive de collection de séance | BLOCKED |
| [05](../exams/exam-05/README.md) | exam05-broken ou seed rejoué par l’opérateur | BLOCKED |
| [06 Aurore](../exams/exam-06/README.md) | 03-ready, bare scellé, ressources locales et preuve graphique | BLOCKED |
| [07 Méridien](../exams/exam-07/README.md) | 03-ready, snapshot distinct avec disque réservé et dépôt signé | BLOCKED |
| [08 Sillage](../exams/exam-08/README.md) | exam08-sillage-broken ou seed attesté, RPM System Roles | BLOCKED |

Les mutations réelles se font dans une copie du scénario et une à la fois. Relever le sous-critère qui doit échouer pour un mode de fichier incorrect, un service désactivé, une entrée persistante absente, une mauvaise source de montage ou un export NFS en écriture. Restaurer ensuite la base prévue.

## 9G · Parc entreprise autonome

Exporter le seul projet et garder une deuxième copie de confiance au même SHA. Suivre le [protocole du parc](../projects/24-enterprise-infrastructure/solution/enterprise/validation.md), une première fois avec stockage désactivé puis sur un clone avec réactivation et réservation attestée sur infra01. Mesurer déploiement, contrôle, rejeu, dérive, persistance et reconstruction. Consigner les tâches de stockage réellement exécutées et leurs hôtes, en exigeant uniquement infra01 dans le scénario activé. Reprendre les trois runtimes dans les deux variantes.

État de la phase · **BLOCKED** sur RHEL. Les fixtures locales exercent la sélection de stockage, le refus de rôle manquant et la réparation de l’export runtime.

## Niveaux de preuve

| État | Condition |
| --- | --- |
| STATIC_VALIDATED | Sources, sélection déclarée, syntaxe et lint contrôlés. |
| LOCAL_VALIDATED | Commandes ou modules exercés avec des données et ressources locales constatées. |
| OFFLINE_VALIDATED | Installations ou déploiement exercés dans le périmètre fermé relevé. |
| OCI_VALIDATED | Image attestée et exécution dans le runtime OCI observée. |
| DEVCONTAINER_VALIDATED | Usage du conteneur observé. La preuve indique CLI ou interface graphique. |
| VM_VALIDATED | Scénario réellement exécuté sur RHEL 10 avec le reçu complet correspondant. |
| EXAM_ASSESSED | Correction complète par observations et preuves opérateur, sur les phases requises. |
| BLOCKED | Prérequis absent identifié. |
