# Préparer et utiliser le laboratoire hors ligne

## 1. Choisir le mode de pratique

| Mode | Ressources et déroulement |
| --- | --- |
| Formation hors ligne | Gardez le dépôt, les cours, les exemples et les corrigés sur le contrôleur. Travaillez dans un venv ou un EE préparé. Pour les TP distants, conservez le réseau privé entre contrôleur et VM. |
| Simulation d’examen | Ouvrez uniquement l’énoncé dans une session dédiée. Coupez l’accès Internet et fermez les outils d’IA, notes personnelles, cours et corrigés. Utilisez uniquement les aides locales autorisées par les consignes applicables à votre session. |

Red Hat indique que l’EX294 se déroule sans Internet et interdit d’apporter des documents papier ou électroniques. Les consignes de votre examen déterminent les aides livrées avec l’environnement que vous pouvez utiliser. Retrouvez-les avant la session. [Page EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux) · [FAQ des examens à distance](https://www.redhat.com/en/resources/certification-remote-exams-FAQ)

## 2. Préparer avec Internet

Prévoyez Linux, CPython 3.12 avec `venv` et un pip opérationnel sur le poste de **préparation**, Bash, Git et OpenSSH. Sur la destination, CPython et `venv` suffisent pour amorcer pip depuis son wheel vérifié. Les paquets système du contrôleur et des nœuds RHEL sont préparés séparément. La section [dépôt RPM](offline-rhel10.md) décrit leur périmètre. Pour l’option EE, préparez un moteur OCI local. Les commandes ci-dessous utilisent Docker, qui a servi aux essais WSL. Les scripts acceptent également Podman.

Le lot Python conserve les versions du dépôt et ajoute les épingles Runner `2.4.3` et pip `25.3`. `pip download --only-binary=:all:` résout les dépendances sur l’environnement de préparation. Le manifeste relève la distribution, sa version, l’architecture, l’ABI CPython et la version de glibc. Le vérificateur exige la même combinaison à l’arrivée. Préparez un bundle distinct sur une plateforme représentative de chaque cible, en particulier pour RHEL 10. Les tags des wheels restent visibles dans le manifeste et pip contrôle leur compatibilité lors de l’installation. [Référence pip download](https://pip.pypa.io/en/stable/cli/pip_download/)

Depuis la racine du dépôt, dans le venv du poste connecté. Choisissez un répertoire parent existant et un nom de destination inédit. Pour les outils et Galaxy seuls, exécutez `bash scripts/prepare-offline.sh "$bundle"`. Pour joindre les deux images EE, utilisez cette séquence.

```bash
bundle=/chemin/prive/ex294-bundle
export EX294_OCI_ENGINE=docker
bash projects/22-navigator-ee/solution/prepare-ee.sh
bash projects/22-navigator-ee/solution/build-ee.sh
bash scripts/prepare-offline.sh "$bundle" --engine docker
```

Le `wheelhouse` contient une seule version de chaque distribution résolue. `wheels.lock` associe chaque version à son SHA-256. La résolution initiale de Galaxy inclut les dépendances transitives et conserve les versions de `ansible.posix` et `community.general`. L’archive `labops.training:1.0.0` provient du cours et trois archives de rôles proviennent des projets 19 et 20. `requirements.yml` est un document YAML écrit en syntaxe JSON pour faciliter sa vérification. Exécutez Galaxy depuis la racine du bundle si vous l’inspectez manuellement, car ses chemins sont relatifs au répertoire courant. [Téléchargement de collections avec Galaxy](https://docs.ansible.com/projects/ansible-core/2.16/collections_guide/collections_downloading.html)

Mesures du bundle sous WSL Ubuntu 24.04 x86-64, CPython 3.12, glibc 2.39, Docker 29.2.0 le 3 décembre 2026.

| Ressources | Nombre | Octets |
| --- | ---: | ---: |
| Wheels | 51 | 18 873 880 |
| Collections | 3 | 2 967 700 |
| Rôles | 3 | 2 586 |
| Archive OCI avec les couches communes | 1 | 175 043 584 |
| Verrous, requirements et reçus EE | 5 | 16 520 |
| Manifeste JSON | 1 | 26 932 |
| Total sur le support, hors dépôt et environnement installé | 64 | 196 931 202 |

Comptez l’espace supplémentaire du venv, des couches OCI décompressées et de la copie de transfert utilisée par le test. La taille et la composition des bundles suivants dépendent du moteur et de la résolution initiale. Conservez les fichiers exacts pour rejouer l’installation observée.

## 3. Transférer et vérifier

Copiez le répertoire entier vers le support approuvé, avec une copie du dépôt au commit correspondant. Évitez les clés privées, caches d’identifiants et mots de passe dans le transfert. Conservez la référence du manifeste avec le SHA Git et la plateforme dans un emplacement protégé en écriture. Transmettez le SHA-256 du manifeste séparément, via un registre de livraison authentifié ou un manifeste signé et vérifié avec la clé de l’émetteur. Une empreinte stockée à côté d’une archive détecte une modification accidentelle. L’identité de la source dépend du canal authentifié utilisé pour obtenir la référence.

Préparez depuis un checkout Git. Les manifestes de schéma 2 contiennent le commit et l’état `clean` ou `dirty`. Préférez un checkout propre et un dossier de sortie hors du checkout ou sous `.lab/`. Avec `dirty`, le commit désigne la base et la copie transportée doit être conservée pour retrouver les modifications. Les anciens manifestes de schéma 1 restent lisibles.

```bash
bundle='/media/transfert/formation EX294'
reference=REMPLACER_PAR_LE_SHA256_RECU
bash scripts/verify-offline.sh "$bundle" --sha256 "$reference"
```

Attendez `OK`, le nombre de ressources, le total d’octets et la confirmation de plateforme. Le script contrôle le format, la date, la plateforme, les chemins, les tailles, tous les SHA-256 et la cohérence des verrous. Le refus désigne le fichier absent, le fichier modifié ou la plateforme incompatible. En cas de refus, comparez le manifeste avec la référence conservée et reprenez le transfert depuis les ressources approuvées.

## 4. Installer et pratiquer

Choisissez une destination absente. Exécutez avec votre utilisateur de laboratoire. L’installation vérifie d’abord le bundle, puis ouvre un venv sans paquets système. Elle amorce pip depuis son wheel et utilise `--no-index --find-links --require-hashes --no-deps`. `pip check` contrôle la fermeture installée et Python compare toutes les versions au verrou. Les collections sont installées depuis les chemins locaux par Galaxy en mode `--offline --no-deps`. Les rôles utilisent des archives locales explicites et `--no-deps`. [Mode de vérification des empreintes pip](https://pip.pypa.io/en/stable/topics/secure-installs/)

```bash
target="$HOME/ex294-offline"
bash scripts/install-offline.sh "$bundle" "$target" --sha256 "$reference"
source "$target/venv/bin/activate"
export ANSIBLE_HOME="$target/ansible-home"
export ANSIBLE_CONFIG="$PWD/ansible.cfg"
export ANSIBLE_COLLECTIONS_PATH="$target/collections"
export ANSIBLE_COLLECTIONS_SCAN_SYS_PATH=false
export ANSIBLE_ROLES_PATH="$target/roles"
python -m pip check
ansible-galaxy collection list -p "$target/collections"
ansible-doc community.general.ini_file
ansible-playbook -i localhost, projects/04-yaml-first-playbooks/micro-labs/playbook.yml
```

Le venv garde ses chemins d’installation. Déplacez le bundle et relancez l’installation dans une nouvelle destination pour changer d’emplacement. Le contrôle compare l’ensemble exact des distributions installées aux versions du verrou, puis vérifie la présence et les contraintes de versions des dépendances des collections. Une fermeture Python incomplète peut passer le contrôle des empreintes et être refusée par `pip check`. Après une erreur d’installation, examinez le message du sous-processus et utilisez une destination neuve pour le rejeu.

### Execution Environment

Pour le transfert OCI, ajoutez `--engine docker` à la commande d’installation et utilisez une destination neuve. Le moteur doit être actif. Si un tag attendu désigne déjà une autre image, le script refuse et vous pouvez choisir un moteur isolé. `docker load` lit l’archive locale et le script compare les identifiants des deux images et leur architecture aux reçus. Le digest UBI, l’identifiant d’entrées et l’identifiant final sont consignés dans `ee-inputs.lock` et `ee-image.txt`. `runtime-versions.txt` relève les versions d’outils, paquets et collections.

```bash
export EX294_OCI_ENGINE=docker
export EX294_EE_STATE="$target/ee"
bash projects/22-navigator-ee/solution/assert-ee-image.sh
docker run --rm --pull=never --network none localhost/ex294-ee:2.16.15 ansible --version
bash projects/22-navigator-ee/solution/build-ee.sh
bash projects/22-navigator-ee/solution/check-ee.sh
```

`build-ee.sh` vérifie l’image d’entrées, utilise `--network none` et écrit un nouveau reçu final pour l’image reconstruite. Il actualise le tag local. Conservez le reçu transféré dans le bundle de référence. Comparez les listes RPM et pip, les collections, l’utilisateur et les résultats des sondes. Des métadonnées du moteur ou de la construction peuvent modifier l’identifiant final même lorsque le comportement et les versions restent identiques. `check-ee.sh` compare l’identifiant avant chaque appel Navigator et utilise `pull.policy: never`. N’utilisez pas le même tag pour des constructions concurrentes pendant le TP.

Le [projet 23](../projects/23-git-vscode/solution/git-workspace.md) utilise le même tag local. Vérifiez le reçu avant `devcontainer up`, dans une copie de travail. Le test CLI mesure le lancement, les commandes exécutées et les montages. Une séance dans VS Code implique également ses propres composants et extensions.

### Prouver l’isolement

Exécutez `bash scripts/test-offline.sh "$bundle" "$reference"` dans une VM jetable sans réseau externe ou un espace réseau Linux où seule `lo` existe. Sur un contrôleur de test Linux, un opérateur habilité peut isoler uniquement le processus de validation avec la commande suivante. Lancez-la avec des fichiers lisibles par votre utilisateur de laboratoire et Python 3.12 dans son chemin.

```bash
sudo unshare --net -- runuser -u "$(id -un)" -- \
    bash scripts/test-offline.sh "$bundle" "$reference"
```

Le test exige l’absence d’interface externe, vérifie l’échec TCP et DNS, puis installe depuis un emplacement différent. Il exerce les modules des collections, les rôles, la documentation, les micro-TP et Git vers un dépôt bare local. Les cas négatifs couvrent une wheel manquante, une archive corrompue, un manifeste mal formé, l’architecture, le SHA de référence et un requirements qui tente d’introduire une URL. Pour la preuve OCI, démarrez un **moteur vierge distinct** dans une VM ou un espace réseau sans Internet, pointez `DOCKER_HOST` vers son socket Unix puis vérifiez qu’une exécution avec `--pull=never` échoue avant l’import. Reprenez ensuite les étapes d’import et de reconstruction. Retrouvez les périmètres et résultats dans le [journal de validation](validation.md).

## 5. Retrouver la syntaxe sur place

| Besoin | Recherche et résultat à relever |
| --- | --- |
| Découvrir un module | `ansible-doc -l \| grep -Ei 'filesystem\|mount'`. Relevez le FQCN et vérifiez que la collection attendue est installée. |
| Amorcer une tâche YAML | `ansible-doc -s ansible.builtin.copy`. Relevez l’imbrication et les noms d’options, puis ouvrez le document complet. |
| Types, valeurs et retours | `ansible-doc ansible.builtin.copy`. Dans `OPTIONS`, comparez `type`, valeurs admises et défaut. Dans `EXAMPLES`, vérifiez l’indentation. Dans `RETURN VALUES`, repérez les clés et leur condition de retour. |
| Mots-clés | `ansible-doc -t keyword -l` puis `ansible-doc -t keyword serial`. Vérifiez le niveau d’application du mot-clé. |
| Filtres et tests Jinja2 | `ansible-doc -t filter -l` ou `ansible-doc -t test -l`. Ouvrez `ansible.builtin.dict2items` ou `ansible.builtin.match` dans le type correspondant. Affichez les types avec `type_debug` avant de combiner les étapes. |
| Sources de données | `ansible-doc -t lookup -l` puis `ansible-doc -t lookup ansible.builtin.file`. Repérez la machine sur laquelle le fichier est lu et la forme des valeurs retournées. |
| Configuration | `ansible-config list` pour les clés et leurs correspondances INI et environnement. `ansible-config dump --only-changed` pour les réglages actifs et leur origine. |
| Documentation du runtime | `ansible-navigator doc ansible.builtin.copy -m stdout`. Comparez à `ansible-doc` du venv si vous utilisez un EE. Contrôlez `ansible-navigator settings --effective -m stdout`. |
| Linux | `man -k mount`, `man 5 fstab` ou `info coreutils 'sort invocation'`. Si le sommaire de `man -k` est vide, ouvrez le nom connu directement ou consultez `/usr/share/doc`. |
| Bibliothèque Python | `python -m pydoc pathlib.Path`. Lisez la signature et cherchez les paramètres dans la description de la méthode. |
| RHEL System Roles | `rpm -ql rhel-system-roles \| grep /usr/share/doc` sur le contrôleur RHEL. Ouvrez le README du rôle de la version installée, puis identifiez ses variables et le format des exemples. |

Quand une commande échoue, relevez le nom de la tâche, l’hôte et le premier message. Reproduisez avec une tâche et une cible locale lorsque le module le permet. Ajoutez une assertion sur le résultat observable avant de rejouer sur les cibles du TP.

### Défis de recherche chronométrés

Travaillez à partir des besoins ci-dessous. Notez votre commande de recherche, le FQCN ou le mot-clé et un résultat observable. En formation, comparez ensuite avec le [corrigé séparé](offline-answers.md).

| Nº | Durée | Besoin |
| ---: | ---: | --- |
| 1 | 4 min | Déposer trois lignes de texte sur la cible sans créer de fichier source. Fixer le mode à `0640`. Trouver un champ du résultat exploitable après écriture. |
| 2 | 4 min | Modifier une option dans une section INI et laisser l’autre section intacte. Trouver la syntaxe minimale avec le chemin et la section. |
| 3 | 3 min | Appliquer une mise à jour hôte par hôte. Trouver où déclarer le nombre d’hôtes traités ensemble et donner une valeur valide. |
| 4 | 4 min | Parcourir le dictionnaire `{httpd: started, chronyd: stopped}` avec une boucle de tâches. Trouver une transformation, donner son type de sortie et écrire son premier élément. |
| 5 | 4 min | Admettre `web07` et refuser `web07-old` dans une condition. Trouver le test, son type de résultat et une expression qui contrôle toute la chaîne. |
| 6 | 4 min | Lire un avis local au contrôleur pour alimenter une variable. Déterminer le type du résultat et ce qui arrive au caractère de fin de ligne par défaut. |
| 7 | 4 min | Savoir si la vérification SSH vient d’un fichier ou d’une variable d’environnement. Trouver le nom de la clé INI, la variable et la commande qui affiche la provenance active. |
| 8 | 4 min | Relever l’option qui sélectionne la colonne de tri, puis trier numériquement `web 10` et `infra 2` selon leur deuxième champ. Utiliser uniquement le manuel local du programme. |
| 9 | 4 min | Construire un instant UTC depuis Python en passant un fuseau explicite. Trouver la signature locale et afficher une chaîne ISO 8601 avec le décalage. |
| 10 | 6 min | Sur un contrôleur RHEL doté des rôles système, retrouver dans le RPM le README du rôle de synchronisation horaire. Identifier la variable des serveurs, le nom de son champ d’adresse et le type de l’indicateur de démarrage rapide. |
