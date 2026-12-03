# Validation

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
