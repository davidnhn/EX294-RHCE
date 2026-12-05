# Validation

Le [registre RHEL 10 du lot 9](vm-validation.md) suit la préparation du parc, l’attestation des VM et la validation des 25 projets et des huit examens.

## Niveaux de preuve

| Niveau | Contrôle | Preuve |
| --- | --- | --- |
| Statique | YAML, syntaxe Ansible, lint, scripts shell | Commandes de CI avec code de sortie |
| Local | Inventaire, configuration, découverte de modules et cas d’échec | Assertions sur les groupes et sorties réelles |
| VM | Déploiement puis contrôle indépendant | SSH, identité, RPM, systemd et HTTP |
| Idempotence | Exécuter le playbook deux fois, en mode normal | `changed=0` au second passage, état contrôlé |
| Persistance | Redémarrer les cibles une par une | Nouvel ID de boot et mêmes contrôles fonctionnels |
| Reconstruction | Restaurer le snapshot antérieur au déploiement | Échec attendu du test avant, réussite après rejeu |

`--check` simule les modules compatibles. Un nouveau paquet peut rester indisponible pour les tâches suivantes en simulation. `--syntax-check` vérifie le chargement du playbook. Une vérification sur VM utilise les commandes et protocoles propres au service. Les changements initiaux peuvent varier suivant le snapshot.

## Rejouer les contrôles

Sur Linux, activez un venv Python 3.12 depuis la racine du dépôt et lancez les mêmes commandes que la [CI GitHub](../.github/workflows/validate.yml).

```bash
python -m pip install -r requirements-dev.txt -r requirements-navigator.txt
python -m pip check
ansible-galaxy collection install -r requirements.yml
bash scripts/test-static.sh
ansible-navigator inventory -i inventories/lab/hosts.yml --graph
ansible-navigator doc ansible.builtin.copy
ansible-navigator run projects/02-ansible-configuration/solution/playbook.yml -i localhost,
```

Le script local utilise `visudo` pour le cas invalide. Sur WSL avec un clone dans `/mnt/c`, indiquez le fichier de configuration avec `export ANSIBLE_CONFIG="$PWD/ansible.cfg"` avant les commandes Navigator.

Sur les VM, commencez par le [contrôle de préparation](../projects/00-lab-environment/02-guided-lab.md) exécuté en console. Depuis `control`, suivez l’[amorçage](../projects/03-ssh-bootstrap/02-guided-lab.md) et contrôlez SSH, les attributs de la clé et sudo. Le [défi web](../projects/04-yaml-first-playbooks/05-exam-challenges.md) enchaîne convergence, redémarrage séquentiel et restauration de `03-ready`. Enregistrez la version de RHEL, les versions Ansible, le snapshot et les résultats des contrôles avant et après. Les stations RHCSA qui nécessitent la console, le stockage ou une source locale ont leurs propres preuves.

## Journal

| Date | Périmètre | Exécution |
| --- | --- | --- |
| 2026-12-02 | Lot 0 | Sources officielles EX294, EX200, AU294, RHCE et compatibilité documentaire examinées |
| 2026-12-02 | Lot 0 | Résolution des versions épinglées sous Ubuntu WSL, Python 3.12.3. Installation des outils et `pip check` réussis |
| 2026-12-02 | Lot 1, statique | `scripts/test-static.sh` a réussi sous Ubuntu WSL, avec yamllint, neuf appels à `--syntax-check`, ansible-lint sur onze fichiers et `bash -n` |
| 2026-12-02 | Lot 1, fonctionnel local | Parité INI/YAML, patterns, script RHCSA, playbook local, Navigator en mode natif et cycle Git clone/add/commit/push vers un dépôt bare local vérifiés |
| 2026-12-02 | Lot 1, scénarios négatifs | Six rejets observés pour les motifs attendus. Groupe erroné, module inconnu, sortie de script incorrecte, reboot sans confirmation, cible locale hors périmètre et fichier sudoers invalide |
| 2026-12-02 | Lot 1, intégration VM | En attente de quatre VM RHEL 10. Les vérifications SSH, sudo, DNF, systemd, HTTP, idempotence, reboot et restauration sont documentées |
| 2026-12-02 | CI hébergée | Workflow créé. Ses commandes ont été exécutées sous WSL. Le dépôt local ne comporte pas de remote GitHub |
| 2026-12-02 | Lot 2 | Suite WSL réussie avec 27 points d’entrée de playbooks, ansible-lint sur 33 fichiers et les contrôles locaux existants. Les scénarios exécutés sur les nœuds attendent le laboratoire RHEL |
| 2026-12-02 | Lot 3 | Installation des collections 1.6.2 et 10.7.0. Suite isolée WSL réussie avec 51 points d’entrée de playbooks et lint sur 57 fichiers. Archive réelle produite, rejouée puis restaurée, expression du timer analysée et chemin disque non stable refusé sans accès au bloc |
| 2026-12-02 | Lot 4 | Suite WSL réussie avec 69 points d’entrée de playbooks. Collection construite, installée, documentée puis exécutée sur localhost. Rôle autonome installé depuis son tarball. Contrôles natifs Core, collections, configuration Navigator et Git exécutés |
| 2026-12-02 | Lot 4, intégration | Construction OCI, Dev Containers, RPM RHEL System Roles et projet transversal à vérifier dans le laboratoire |
| 2026-12-02 | Lot 5 | Syntaxe et lint des cinq corrigés, du scénario de préparation et des sondes. Cinq tests unitaires passent, y compris le score complet et la preuve manquante. Le correcteur retourne zéro avec collecte incomplète sur un inventaire local sans marqueur |
| 2026-12-02 | Lot 5, Vault | Le générateur a créé une fixture chiffrée depuis une source de mot de passe temporaire. Le déchiffrement local a confirmé l’empreinte de correction sans afficher la valeur |
| 2026-12-02 | Lot 6 | Suite finale WSL réussie avec 76 points d’entrée de playbooks, lint sur 87 fichiers, cinq tests unitaires, sept rejets attendus, 25 projets, 120 entrées d’objectifs et 335 liens relatifs vérifiés |
| 2026-12-02 | Lot 6, exécution locale | Navigator natif, contrôle de convergence sur localhost, interprétation de l’artefact JSON du correcteur et audit des barèmes exécutés |
| 2026-12-02 | Intégration restante | Aucune VM de laboratoire trouvée. Les déploiements RHEL, les reboots, le rejeu sur snapshots et les notes sur systèmes réels demandent les quatre VM. Le runtime OCI et Dev Containers demandent aussi un moteur disponible |

## Ajustements issus des essais

Le scénario de reprise JSON reconnaît le message produit par Core 2.16 pour un rejet de validation. Les contrôles natifs conservent leurs exceptions de lint sur les seules tâches de lecture concernées. L’aide Galaxy a demandé la description de chaque option du rôle. L’audit du stockage a ajouté le refus d’un PV détecté par lsblk et absent du rapport LVM. Le générateur de Vault accepte une source de mot de passe privée pour les essais sans terminal.

## Remédiation V2

| Date | Périmètre | Exécution |
| --- | --- | --- |
| 2026-12-03 | Lot 1, CI locale | Sous WSL, pip check, lint YAML, syntaxe de 77 points d’entrée, ansible-lint sur 90 fichiers et suite CI locale réussis. Les 48 FQCN et leurs paramètres déclarés ont été comparés à ansible-doc dans Core 2.16.15 et les collections épinglées. |
| 2026-12-03 | Lot 1, régressions | 14 tests LVM simulés et 8 tests du contrôle de convergence réussis. Essais Ansible réels sur localhost et deux alias locaux. Convergence complète acceptée. Récapitulatif incomplet, échec récupéré et échec ignoré refusés. |
| 2026-12-03 | Lot 1, VM RHEL 10 | **BLOCKED**. Les VM du laboratoire sont absentes de VirtualBox. En environnement préparé, exécuter `bash scripts/test-vms.sh --reboot` et les scénarios du TP LVM avec le lien by-id de la VM. |

[Audit des 25 projets](remediation-audit.md)

| Date | Périmètre | Exécution |
| --- | --- | --- |
| 2026-12-03 | Lot 1.1, provenance | Le blob Git `bfb9e843f9f54838abca0dfb619488352a206155` était identique sur GitHub et en local. La lecture YAML de l’ancien blob a confirmé deux tâches DNF, dont une à l’état invalide. Le job static du run GitHub Actions 47141575804 avait conclu à success. |
| 2026-12-03 | Lot 1.1, suite WSL complète | pip check, lint YAML, syntaxe de 77 points d’entrée, ansible-lint sur 90 fichiers, 38 tests unitaires, sept rejets attendus et les trois commandes Navigator ont réussi. L’assertion Ansible locale a accepté quatre tailles et rejeté cinq cas. `ansible-doc` a confirmé la valeur DNF `present`. |
| 2026-12-03 | Lot 1.1, contrôle de convergence | Un passage complet sur localhost a réussi. Le script a refusé `ANSIBLE_RUN_TAGS=preflight` et un `[tags]` avec `skip = validation` avant tout playbook. Les fixtures NFS distinguent un client monté en ro d’un serveur exportant en rw. |
| 2026-12-03 | Lot 1.1, intégration RHEL 10 | **BLOCKED** tant que les VM sont absentes. Utiliser les projets 15 et 16 depuis control, puis `bash scripts/test-vms.sh --reboot` avec le stockage exercé sur le disque by-id de la VM. |
| 2026-12-03 | Lot 2, projets 04 à 06, CI WSL | `pip check`, lint YAML, syntaxe de 80 points d’entrée, ansible-lint, 38 tests unitaires, huit échecs attendus et les trois commandes Navigator ont réussi. Les versions Core 2.16.15 et collections 1.6.2 et 10.7.0 ont été utilisées. |
| 2026-12-03 | Lot 2, preuves locales 04 à 06 | Les trois micro-TP ont exécuté leurs assertions. Sur des copies temporaires, les corrections A ont confirmé le retour au mode `0644`, la valeur de repli quand `web_team` manque et les décomptes `3/3/0` et `3/2/1`. La syntaxe clé-valeur a donné `str` et le JSON `bool` pour `false`. L’attente sur fichier absent a produit deux relances avant l’échec. |
| 2026-12-03 | Lot 2, intégration RHEL 10 | **BLOCKED**. Les déploiements Apache, rapport JSON et marqueurs, ainsi que leurs vérifications indépendantes sur les VM, restent à exécuter dans le laboratoire préparé. |
| 2026-12-03 | Généralisation, références 04 à 06 | Sous WSL, types YAML et sauts de ligne vérifiés, traitement différent de `false` selon la syntaxe CLI, priorité de l’extra-var, pipeline sur deux alias et attente qui réussit à la troisième tentative. |
| 2026-12-03 | Généralisation, micro-TP 07 à 10 | YAML et ansible-lint hors ligne réussis sous WSL. JSON normal et récupération avec `rescued=1`, notification unique et rejeu à zéro, catalogue et édition de fichier convergents, inclusion sous tag contrôlée. |
| 2026-12-03 | Généralisation, administration 11 à 18 | Création de l’archive, rejeu identique, modification et restauration à l’octet près vérifiés sous WSL. Les manipulations RPM, comptes, systemd, SELinux, stockage, NFS et sysctl du laboratoire RHEL 10 restent **BLOCKED**. |
| 2026-12-03 | Généralisation, suite WSL | `pip check`, lint YAML, syntaxe de 87 points d’entrée, ansible-lint hors ligne sur 105 fichiers, 38 tests unitaires, huit échecs attendus et les trois commandes Navigator ont réussi. L’audit final de la documentation compte 25 constructions autonomes, 125 questions et réponses séparées, 120 objectifs, cinq examens et 528 liens relatifs valides. |
| 2026-12-03 | Généralisation, variantes locales | Le handler se déclenche une fois lors du passage à `maintenance`, le catalogue ajoute `beta` sans dupliquer le bloc géré et un include avec condition fausse est écarté. Le changement de profil du rôle préserve le schéma et son rejeu donne zéro changement. Le test Vault chiffre une fixture privée, vérifie le mode et l’empreinte, puis contrôle le rejeu après rekey et l’absence de la valeur dans la sortie `--diff`. |
| 2026-12-03 | Généralisation, corrections exécutées | Extraits des corrections 01, 02, 04, 05, 06 et 20 exécutés sous WSL. Rapport et code d’erreur shell, inventaire et ping, copie et mode, diagnostics de variables et résultat filtré vérifiés. Collection `labops.training:1.0.0` construite, installée dans un dossier isolé et invoquée deux fois avec contrôle du texte. Navigator du projet 22 exécuté en mode natif. Le play Git du projet 23 a été validé depuis le second clone après contrôle du SHA du dépôt bare. |
| 2026-12-03 | Généralisation, limites d’intégration | **BLOCKED** pour SSH, sudo, DNF, services, SELinux, montage, stockage, reboot et reconstruction sur les VM RHEL 10. Les preuves OCI et Dev Containers demandent le moteur et l’image du parcours. Les exercices sur ces environnements disposent d’énoncés, d’attendus et de corrections. |

## Lot 3 · Scénarios de déploiement

| Périmètre | Exécution et résultat |
| --- | --- |
| Suite WSL complète | `pip check`, lint YAML, syntaxe de 110 points d’entrée, ansible-lint sur 133 fichiers sans avertissement, 38 tests unitaires, huit échecs attendus de la suite existante et les trois commandes Navigator natives réussis. L’audit vérifie 25 projets, 120 objectifs et cinq examens. |
| Rapports et fichiers | Le calcul matériel accepte deux disques, une taille manquante et une liste vide. Le bloc hosts est trié, conserve localhost, ignore une adresse absente et converge. Un nom en double et un chemin temporaire redirigé par lien sont refusés avant écriture. |
| Comptes | Les deux modes sur l’inventaire réel valident les listes sélectionnées sans connexion ni modification de compte. Le compte temporaire passe de la liste de création à la liste de retrait sur le web. Le profil infrastructure reste identique. |
| Stockage et NFS | Fixtures LVM pour VG absent, seuil d’extents et source incorrecte. Les régressions NFS contrôlent les exports chargés, y compris le cas où le serveur expose en rw et les clients demandent ro. Les tests ne manipulent aucun bloc ni montage réel. |
| Archive et rôle autonome | `community.general.archive` produit un tar gzip à membre unique. Un rejeu stable donne `changed=0`. Un contenu modifié est restauré à l’octet près par tar. Le rôle autonome est installé par Galaxy depuis une archive locale via requirements, exécute la notice paramétrée et converge. |
| Ateliers 24 | Le répertoire vierge est assemblé sous WSL. Les deux déploiements et les deux validations passent `--syntax-check` et `--list-hosts` avec les trois alias attendus. |
| Intégration | **BLOCKED** sur les VM RHEL 10 pour les transactions RPM, les comptes et leurs accès, Apache et les refus réseau réels, LVM, NFS, sysctl, les RHEL System Roles et les preuves après reboot. Aucun essai OCI ou Dev Containers dans ce lot. |

## Lot 4 · Corrections résiduelles

| Périmètre | Exécution |
| --- | --- |
| Compte 12 et vhost 13 | Contrôles de syntaxe des nouveaux vérificateurs de comptes sous WSL. La comparaison Vault/shadow, les droits sudo et la réponse du vhost sont à observer sur les VM RHEL 10. |
| Archive 17 | Sous WSL, reconstruction après gzip tronqué, membre supplémentaire et membre symbolique. Rétablissement du mode `0600` avec comparaison des octets de l’archive intacte. |
| Atelier 24 | Sous WSL, deux configurations générées. `ansible --version` et `ansible-config dump --only-changed` prouvent le fichier et l’inventaire propres à chaque atelier, avec vérification des clés d’hôte active. Syntaxe et cibles vérifiées pour les deux déploiements et leurs contrôles. Les phases sur VM restent **BLOCKED**. |

## Lot 4 · Preuves par runtime

| État | Périmètre effectivement exercé |
| --- | --- |
| **STATIC_VALIDATED** | Sous WSL, 114 points d’entrée vérifiés et cinq contrôles de syntaxe supplémentaires dans les projets temporaires. Lint réussi sur 137 fichiers sans avertissement. Configuration Dev Container, 657 liens relatifs, 38 tests unitaires et huit échecs attendus confirmés. |
| **LOCAL_VALIDATED** | Navigator 25.5.0 natif en mode stdout et interactif dans un pseudo-terminal, état `Successful` puis sortie par `:quit`. Configuration effective, inventaire, documentation, liste des collections, artefact JSON et replay vérifiés. Inventaire vide, mode invalide et agent absent reproduits. Cycle Git complet vers un bare local, même SHA dans le second clone, fichier identique et rejeu à zéro. |
| **OCI_VALIDATED** | Docker 29.2.0 sous WSL, `linux/amd64`. Préparation depuis le [digest UBI public](../projects/22-navigator-ee/solution/ubi9.ref), constructions suivantes sans réseau depuis la même image d’entrées, listes RPM, pip et collections identiques après comparaison. Image exécutée en UID 1000 avec Python 3.12.16 et Core 2.16.15. Navigator a exécuté les deux sondes et lu l’inventaire et les collections. Montages en lecture seule, empreinte synthétique, socket agent accessible et `HOST_KEY_CHECKING=True` prouvés en conteneur. Les diagnostics d’image, de collection et de fichier absents ont été reproduits. |
| **DEVCONTAINER_VALIDATED** | Configuration du dépôt ouverte via `@devcontainers/cli 0.80.3` sous WSL. `/workspace` accessible en écriture, utilisateur `ex294`, socket Docker absent, Git 2.52.1, Core 2.16.15, ansible-lint 24.9.2 et Navigator 25.5.0 vérifiés. Lint, sonde réelle et cycle Git complet jusqu’au second clone et au rejeu à zéro exécutés dans le conteneur. |
| **BLOCKED** | `VM_VALIDATED` attend les VM RHEL 10, leurs empreintes attestées et le réseau privé du laboratoire. Le déploiement distant et ses preuves de convergence, les observations sudo, vhost et persistance restent dans ce périmètre. La variante officielle Red Hat demande l’accès au registre approuvé. |

L’ouverture a été réalisée par le CLI Dev Containers. La fenêtre VS Code et ses extensions restent à observer dans une séance d’éditeur. Pour Navigator 25.5.0 avec Docker 29.2.0, `images` a renvoyé `KeyError: 'tag'`. Le contrôle a utilisé `docker image inspect`. Les sondes, `collections`, `inventory` et `doc` ont fonctionné dans l’EE.

### Commandes de validation exécutées

Depuis la racine du dépôt côté WSL, dans le venv du parcours. Les commandes OCI ont utilisé un démon Docker de test isolé.

```bash
python -m pip check
bash scripts/test-static.sh
ansible-navigator inventory -i inventories/lab/hosts.yml --graph
ansible-navigator doc ansible.builtin.copy
ansible-navigator run projects/02-ansible-configuration/solution/playbook.yml -i localhost,
EX294_OCI_ENGINE=docker bash projects/22-navigator-ee/solution/prepare-ee.sh registry.access.redhat.com/ubi9/ubi:9.6
EX294_OCI_ENGINE=docker bash projects/22-navigator-ee/solution/build-ee.sh
EX294_OCI_ENGINE=docker bash projects/22-navigator-ee/solution/check-ee.sh
bash projects/23-git-vscode/solution/git-lab.sh
```

Le Dev Container a été lancé avec `devcontainer up --workspace-folder "$work"` sur une copie de travail temporaire. Les commandes `devcontainer exec --workspace-folder "$work" ansible-lint --offline probe.yml` et `devcontainer exec --workspace-folder "$work" bash projects/23-git-vscode/solution/git-lab.sh`, ainsi que l’exécution Navigator native de la sonde, ont confirmé les outils et le fichier de configuration dans le conteneur.

## Lot 5 · Transfert et preuves hors ligne

Essais du 3 décembre 2026 dans Ubuntu 24.04 x86-64 sous WSL avec CPython 3.12.3, glibc 2.39, Docker 29.2.0 et Dev Containers CLI 0.80.3. Les commandes et mesures du bundle figurent dans le [guide](offline.md).

| État | Périmètre effectivement exercé |
| --- | --- |
| **STATIC_VALIDATED** | Suite WSL existante et six tests supplémentaires du manifeste, dont les clés JSON dupliquées, les chemins hors bundle, les liens symboliques et l’architecture. |
| **LOCAL_VALIDATED** | Préparation explicite depuis PyPI et Galaxy, 51 distributions installées et comparées à leur verrou, 3 collections, 3 rôles et 2 images dans le lot transféré. Un identifiant EE erroné a été refusé avant Navigator. |
| **OFFLINE_VALIDATED** | Installation depuis une copie déplacée, avec des espaces dans le chemin, dans un espace réseau WSL limité à `lo`. Échecs réels du TCP sortant et de la résolution DNS externe. `pip check`, versions, `ansible-doc` et `ansible-navigator doc`, modules `authorized_key` et `ini_file` exécutés, rôle `labops.training.notice` et rôle autonome rejoués à `changed=0`. Micro-TP 04 à 06, lint sur la sonde 04 et cycle Git bare avec second clone vérifiés. Les deux rôles de catalogue 19, installés depuis les archives, ont aussi produit le JSON attendu puis convergé dans un dossier temporaire privé. |
| **OCI_VALIDATED** | Moteur Docker neuf dans un espace réseau sans interface externe. Une image absente avec `--pull=never` a échoué avant import. Les deux images transférées ont été importées et contrôlées par identifiant. `build-ee.sh --network none` au niveau du moteur, sondes et lecture de documentation Navigator avec `pull.policy: never` réussies. Comparaison exacte des relevés entre image importée et image reconstruite, sous le même utilisateur. Le relevé antérieur des entrées différait par le chemin de plugins dans `HOME`, avec le même inventaire RPM, pip et Galaxy. |
| **DEVCONTAINER_VALIDATED** | CLI 0.80.3 sur le moteur déconnecté, avec identité du conteneur comparée au reçu local. Utilisateur `ex294`, workspace accessible en écriture, socket Docker absent, ansible-lint et cycle Git bare vérifiés dans le conteneur. |
| **BLOCKED** | `VM_VALIDATED` requiert des VM RHEL 10 et les dépôts auxquels donne droit l’abonnement pour éprouver le dépôt RPM, les déploiements et les rôles système. L’interface graphique VS Code et ses extensions restent à tester. |

Référence du manifeste vérifié du lot mesuré `702a162fa3cd1514c9296846cac1fa9790a328d53a2d19f59352553dec719bff`. Archive des images `2ed1deeb64017f8128a8afed1b7adb15efa9636a57c6cf7c03c48c430c25db7c`. Identifiant des entrées `sha256:64ab6b5342d73ec942bb97e536021a20b03fcf36cedcc8b629b14fcaf51a79b2`. Identifiant final importé `sha256:308e61f21f6b552a69863eb66f267545b0a77e207944a6e7da305f945edfa3dc`. Identifiant final reconstruit `sha256:95de68561ed254226c15c656047cfc6013f3f771c584675b91a3ee6651f56237`.

Les refus hors ligne couvrent la wheel Core absente, l’archive ansible.posix altérée, le manifeste de structure invalide, une architecture fictive, le SHA de référence erroné et l’introduction d’une URL dans le requirements. Chaque scénario a échoué avant création de la destination.

### Montages Runner et preuve SSH

Docker `inspect` a relevé les six montages de chacune des six invocations du [contrôle Navigator](../projects/22-navigator-ee/solution/check-ee.sh). Les deux sondes `run` utilisent un projet jetable monté automatiquement avec écriture, en plus de son alias `/workspace` en lecture seule. Les quatre invocations `exec` ou `doc` montent automatiquement un dossier de lancement vide en écriture. Le scénario distant utilise `exec` et vérifie aussi dans `/proc/self/mountinfo` que la source de `/workspace` ne possède aucun alias direct avec écriture. Un second montage volontaire en écriture de cette même source a déclenché le refus.

| Source de l’hôte | Destination | Accès constaté |
| --- | --- | --- |
| Copie du projet | `/workspace` | Lecture seule |
| Copie des empreintes | `/run/ex294-known_hosts` | Lecture seule |
| Dossier de lancement vide, ou copie jetable pour `run` | Même chemin absolu | Écriture |
| Dossier temporaire contenant uniquement le socket de l’agent | Même chemin absolu | Écriture |
| Dossier temporaire Navigator | `/runner` | Écriture |
| Sous-dossier d’artefacts Navigator | `/runner/artifacts` | Écriture |

La liste des sources inspectées excluait le checkout original et ses parents, les dossiers `.ssh` et le fichier de clé synthétique. Le socket permet à l’EE de demander des signatures à l’agent. Le test [SSH synthétique](../projects/22-navigator-ee/solution/check-ee-ssh.sh) a démarré OpenSSH sur `127.0.0.1:2222` dans un espace réseau Docker sans interface externe, partagé avec le client. Il a constaté `ex294` avec la clé chargée, `Host key verification failed` avec une mauvaise clé d’hôte et `Permission denied (publickey)` sans agent.

## Lot 6 · Fiabilité du correcteur

Essais du 4 décembre 2026 sous WSL Ubuntu 24.04, Python 3.12 et Ansible Core 2.16.15. Le [guide](grader.md) décrit le protocole et l’[audit](grader-audit.md) précise les preuves de chaque exigence.

| État | Périmètre effectivement exercé |
| --- | --- |
| **STATIC_VALIDATED** | Validation stricte des cinq rubriques sur 300 points et des références aux 120 objectifs. La suite comprend le lint, les contrôles Ansible existants, les régressions LVM/NFS et les trois commandes Navigator natives. |
| **LOCAL_VALIDATED** | Les cinq rubriques donnent 300/300 sur observations synthétiques complètes et 0/300 si tous les critères évaluables échouent. Tests de mutations par composant, de cycles, d’incompatibilité de preuves et de revue des livrables. Ansible a exécuté les véritables tâches de collecte sur une fixture temporaire avec une commande réussie, un échec natif, un délai et un script local. Le secret synthétique est absent des traces. Un inventaire partiel a produit `BLOCKED` et `score: null` sans connexion aux VM. |
| **OFFLINE_VALIDATED** | Le bundle du lot 5 reste vérifiable. Nouveau manifeste de schéma 2 préparé avec SHA Git et état `dirty`. Dans un espace WSL isolé sans interface externe, le lot relocalisé s’installe et l’ensemble des distributions est comparé au verrou. Sans Jinja2, le bundle et ses empreintes cohérentes passent la vérification d’intégrité, puis `pip check` refuse l’installation. Une modification de métadonnée Galaxy avec archive et manifeste cohérents exige `ansible.posix >=2.0.0,<3.0.0` malgré la présence de `1.6.2`. La vérification refuse cette contrainte avant création de la destination. |
| **BLOCKED** | `VM_VALIDATED` attend les cibles RHEL 10 et les snapshots du laboratoire. Le reboot par alias, la convergence des livrables, les diagnostics réels SSH/sudo, les sources et dimensions LVM, NFS, les services, le pare-feu, SELinux, le dépôt RPM et les opérations de reconstruction restent à exécuter sur ces VM. La recette OpenSSH synthétique reprend le NEVRA mesuré au lot 5. |

Parmi les mutations, le témoin correct sur un mauvais XFS aboutit à 276/300 et ses points dépendants sont explicitement écartés. Le swap actif absent de fstab donne 292/300, le sudo trop permissif 287/300 et le sysctl actif sans configuration persistante 294/300. Une preuve de reboot absente ou identique, un hôte inaccessible et une sonde manquante laissent la note indéfinie. Le rejeu sur des observations de reconstruction divergentes retire les points de reconstruction.

## Lot 7 · Examens Aurore, Méridien et Sillage

| État | Périmètre exercé sous WSL |
| --- | --- |
| **STATIC_VALIDATED** | Huit rubriques à 300 points. Pour chaque nouveau sujet, 19 lignes de tâche et leur pondération comparées au barème. Les points d’entrée des cinq sujets antérieurs restent contrôlés. Syntaxe Ansible des déploiements 06 à 08 et du seed Sillage. [Couverture par tâche](../EXAM-COVERAGE.md). |
| **LOCAL_VALIDATED · 06** | Le bare est préparé avec le garde et les seules données initiales. Le clone charge son propre `ansible.cfg`, montre l’inventaire Navigator et installe `labops.training:1.0.0` hors ligne. La branche publiée dans le bare est récupérée au même SHA dans le second clone. Celui-ci exécute la sonde Navigator en Core 2.16.15. |
| **LOCAL_VALIDATED · 07** | Le Vault synthétique est généré et ses références correspondent aux hashes contrôlés sans affichage. Les tâches du corrigé rendent un JSON des mesures de WSL, le noyau et le contact de repli, ainsi que la ligne du fichier hosts. L’archive Méridien est relue par sa sonde et l’outil d’archive détecte le rejeu inchangé. |
| **LOCAL_VALIDATED · 08** | Le rôle est installé depuis l’archive locale. Une politique de révision textuelle déclenche `rescued=1`. La trace contient `profile=service` et le passage suivant rend `changed=0` et `rescued=0`. Le script de reçu confirme les codes 0, 2 et 3. |
| **LOCAL_VALIDATED · mutations** | Les fixtures des huit sujets donnent la note maximale pour des observations complètes et zéro lorsque tous les critères évaluables échouent. Pour 06 à 08, les mutations vérifient les points partiels, les dépendances, les sondes manquantes, l’hôte inaccessible, la perte d’état après reboot, l’échec de reconstruction, le livrable absent et la revue indisponible. Des tests contrôlent la cohérence des références de séance et le code retour du reçu de convergence. |
| **BLOCKED** | Les déploiements, reboot, reconstructions et prises de snapshots sur RHEL 10 restent à exécuter au lot 9. L’interface de VS Code, les connexions SSH de séance, les transactions RPM signées, les manipulations LVM, les droits de comptes, les rôles système et le réseau privé sont des preuves opérateur ou VM encore à observer. |

Les refus résiduels du lot 6 couvrent aussi la réservation opérateur absente, la perte d’activation après un nouveau `boot_id` dans chacun des cinq anciens sujets et la distinction entre un outil de correction indisponible et le binaire d’un paquet à installer. Aucune commande de restauration n’est déclenchée par le correcteur.

## Lot 8 · Infrastructure d’entreprise autonome

Essais du 5 décembre 2026 sous WSL Ubuntu 24.04, Python 3.12 et Core 2.16.15. Le [protocole entreprise](../projects/24-enterprise-infrastructure/solution/enterprise/validation.md) donne les commandes de preuve et les validations du lot 9.

| État | Périmètre exercé |
| --- | --- |
| **STATIC_VALIDATED** | Les 98 tests existants et trois régressions supplémentaires réussissent. Les huit rubriques, 25 projets et 120 objectifs sont vérifiés. Le lint couvre 146 fichiers du parcours et 29 fichiers Ansible de la variante entreprise. |
| **LOCAL_VALIDATED · examens** | Les commandes réelles des quatre sondes refusent l’accès à `nobody` et réussissent sous root, sur des fichiers et parents temporaires aux modes demandés. Les fiches recouvrent 248 points pour Aurore, 75 pour Méridien et 166 pour Sillage. Le clone Aurore vérifie le bare, l’ascendance, le SHA publié et la configuration active. |
| **LOCAL_VALIDATED · portabilité** | Export du seul projet dans `Espace entreprise`, puis résolution de la configuration de la copie. Installation des collections 1.6.2 et 10.7.0 depuis les archives du bundle et du rôle externe depuis le tarball local. Sélection partielle refusée avant connexion, titres par hôte et de groupe, défaut de rôle et extra-var confirmés avec Core et Navigator natif. Le rôle des rapports et la notice sont rejoués sans changement. |
| **LOCAL_VALIDATED · données** | Le catalogue NFS rendu correspond aux trois sites. Le lecteur accepte l’export limité en lecture seule et refuse la variante serveur en écriture. Une archive réelle est restaurée à l’octet près, puis la variante tronquée est refusée. Le Vault de séance est généré, ouvert et contrôlé sans afficher le jeton. |
| **OCI_VALIDATED · local** | Le bundle a passé la vérification des 63 ressources. Dans un moteur Docker temporaire isolé sans accès réseau, l’index de l’EE importé est `sha256:308e61f21f6b552a69863eb66f267545b0a77e207944a6e7da305f945edfa3dc`. Navigator a lancé Core 2.16.15, lu `/workspace/ansible.cfg` dans le projet exporté monté en lecture seule, affiché le graphe et validé la syntaxe. Le rendu local avec l’extra-var OCI produit les deux pages attendues. |
| **BLOCKED** | Le RPM RHEL System Roles et les VM ne sont pas disponibles pour constater les transactions signées, les états déployés et leur convergence, les refus et écritures LVM, les montages et services distants, le reboot et la reconstruction. L’ouverture graphique du Dev Container reste à observer. |

Le moteur OCI a été lancé avec le stockage containerd pour conserver l’identifiant d’index approuvé. Le premier essai en stockage VFS présentait l’identifiant de configuration au garde du lot 4, qui l’a refusé. La preuve réussie conserve le même garde et la même archive attestée.
