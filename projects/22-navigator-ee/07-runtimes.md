# Choisir, construire et diagnostiquer le runtime

**Prérequis** — projets 02 et 03, venv Linux du parcours, et accès à un moteur OCI pour la phase EE. **Durée conseillée** — 40 min en natif, puis 45 min en EE hors construction. Les déploiements utilisent les deux VM web préparées.

## Identifier qui exécute quoi

| Mode | Python, collections et modules | Configuration, variables et accès |
| --- | --- | --- |
| Core natif | Le venv de `control` ou WSL charge les plugins, rend Jinja et prépare les modules. | `ANSIBLE_CONFIG` sélectionne la configuration. Les données d’inventaire et les modèles sont lus sur le contrôleur. SSH utilise l’agent et les empreintes vérifiées du poste. |
| Navigator natif | Navigator orchestre le même runtime natif. | `ansible-navigator.yml` choisit le mode, l’EE et les artefacts. `ansible.cfg` configure Core. Runner apporte également ses propres réglages d’environnement. |
| Navigator avec EE | Core, Python et les collections chargés viennent de l’image. Pour `localhost` avec `connection: local`, le module s’exécute dans le conteneur. | Les fichiers du projet sont montés pour Core. Les variables Jinja sont résolues dans l’EE. Le socket de l’agent et le fichier de confiance sont transmis à l’exécution. |
| Dev Container VS Code | Le terminal, les extensions et le runtime natif de développement se trouvent dans le conteneur de développement. | Le workspace est monté pour l’édition. Le fichier Navigator du dépôt choisit le mode natif. |
| VM administrée | Le module distant utilise l’interpréteur de la VM, ici `/usr/bin/python3`. | Le module reçoit les paramètres rendus et agit sur les fichiers et services de la cible. La clé privée reste avec l’agent sur le poste. |

```mermaid
flowchart LR
    P["Terminal et fichiers du projet"] --> N["Core natif dans le venv"]
    P --> V["Navigator"]
    V --> N
    V --> E["Core dans l’EE"]
    P -->|"Montage du projet"| E
    N -->|"SSH et paramètres rendus"| R["VM RHEL et Python système"]
    E -->|"SSH et paramètres rendus"| R
```

## Prédire et mesurer en natif

Depuis la racine, activez le venv épinglé, puis comparez le fichier lu par Core au fichier qui configure Navigator. Dans Runner 2.4.3, l’environnement peut appliquer sa propre valeur à `ANSIBLE_HOST_KEY_CHECKING`. Rendez la vérification d’hôtes explicite dès le départ.

```bash
export ANSIBLE_CONFIG="$PWD/ansible.cfg"
export ANSIBLE_NAVIGATOR_CONFIG="$PWD/ansible-navigator.yml"
export ANSIBLE_HOST_KEY_CHECKING=True
p=projects/22-navigator-ee
work=$(mktemp -d)
nav=(ansible-navigator -m stdout --ee false --osc4 false --log-file "$work/nav.log")
ansible --version
"${nav[@]}" --version
"${nav[@]}" settings --effective > "$work/settings.yml"
"${nav[@]}" config dump --only-changed > "$work/core.txt"
"${nav[@]}" inventory -i inventories/lab/hosts.yml --graph
"${nav[@]}" doc community.general.ini_file > "$work/module.txt"
"${nav[@]}" collections > "$work/collections.yml"
"${nav[@]}" run "$p/solution/site.yml" -i localhost, --pae true --pas "$work/natif.json"
"${nav[@]}" replay "$work/natif.json"
```

L’exécution WSL a donné ces valeurs. Le chemin Python varie avec le venv.

```text
ansible-navigator 25.5.0
HOST_KEY_CHECKING(env: ANSIBLE_HOST_KEY_CHECKING) = True
Core 2.16.15 via /tmp/ex294-validation/bin/python
localhost : ok=2 changed=0 unreachable=0 failed=0 skipped=0 rescued=0 ignored=0
```

Dans l’artefact, `plays` est une liste. `plays[0].tasks[-1].res.msg` contient le texte de la dernière tâche. `__host` vaut `localhost` et `__changed` vaut `false`. Comparez au résumé affiché. `replay` relit les événements du fichier. Gardez les artefacts de déploiement réels dans un emplacement privé et vérifiez ce qu’ils contiennent avant de les partager.

Ouvrez aussi le play avec `ansible-navigator run "$p/solution/site.yml" -i localhost, -m interactive --ee false --osc4 false --pae false`. Prédisez le nom du play affiché, sélectionnez sa ligne puis une tâche par leur numéro. Utilisez `:help` puis quittez par `:quit`. En mode stdout, la même exécution s’intègre dans un script de contrôle.

## Préparer puis reconstruire l’image

```mermaid
flowchart LR
    A["Digest public UBI 9"] --> B["Préparer les RPM, roues Python et collections"]
    B --> C["Image d’entrées, reçu et relevé des versions"]
    C --> D["Reconstruire sans réseau ni résolution"]
    D --> E["EE local ex294-ee:2.16.15"]
    E --> F["Vérifier Core, collections, montages et utilisateur"]
```

Le [digest UBI 9](solution/ubi9.ref) correspond à l’image publique utilisée lors de l’essai Docker. [Containerfile.inputs](solution/Containerfile.inputs) installe Python 3.12, pip, OpenSSH, Git, tar, gzip et shadow-utils, crée le venv `/opt/ex294` et utilise les [versions Python](../../requirements.txt), [outils de développement](../../requirements-dev.txt), [Navigator](../../requirements-navigator.txt) et [collections](../../requirements.yml) du projet. Runner est fixé à `2.4.3`. `ansible.posix 1.6.2` et `community.general 10.7.0` résident sous `/usr/share/ansible/collections`.

```bash
export EX294_OCI_ENGINE=docker    # Ou podman sur control.
p=projects/22-navigator-ee
bash "$p/solution/prepare-ee.sh"
bash "$p/solution/build-ee.sh"
bash "$p/solution/check-ee.sh"
```

`prepare-ee.sh` résout les dépendances une fois et écrit `.lab/22/ee-inputs.lock` avec le digest UBI et l’identifiant de l’image d’entrées. `.lab/22/runtime-versions.txt` relève les versions RPM et Python effectivement installées. L’essai a utilisé Python `3.12.16`, Core `2.16.15` et Navigator `25.5.0` sur `linux/amd64`. [Containerfile](solution/Containerfile) ajoute les métadonnées et le workspace `/workspace`, puis choisit `ex294`, UID `1000`. Le contexte de construction contient les recettes et les manifestes, sans clés ni checkout.

Pour reconstruire, relancez `build-ee.sh` avec les mêmes entrées. Il vérifie l’identité avant de construire sans réseau. Sur un autre poste de même architecture et avec le même moteur, transférez aussi l’image d’entrées par `docker image save` et `docker image load`, ou leurs équivalents Podman. Le reçu accompagne l’image et le script le contrôle avant la reconstruction. Pour changer volontairement la base, choisissez un tag approuvé ou passez un nouveau digest à `prepare-ee.sh`, vérifiez le reçu et les versions, puis rejouez les contrôles. Les résolutions des dépendances transitoires et des versions correctives RPM/Python ont lieu lors de cette préparation. Le contenu résolu est conservé par l’image d’entrées. Le Containerfile distinct rend cette frontière explicite. Ansible Builder peut servir à calculer des dépendances de collections dans un autre environnement, tandis que cet exercice utilise la recette directe et le contenu local déjà résolu.

### EE Red Hat officiel

Avec l’abonnement et l’accès au registre approuvés sur `control`, consultez le catalogue de votre version AAP, téléchargez l’EE supporté par digest et relevez `ansible --version` et les collections. Transmettez ce digest avec `EX294_EE_IMAGE` à la [correction distante](solution/remote.md). Vérifiez la présence de Python, OpenSSH, l’UID et la compatibilité des collections avant le déploiement. L’EE UBI de l’exercice a ses propres dépendances et son propre cycle de construction. [Guide Red Hat des EE](https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/get_started-con_gs_execution_env)

```bash
podman login registry.redhat.io
read -r -p 'Référence officielle approuvée avec digest : ' official
podman pull "$official"
podman run --rm "$official" ansible --version
podman run --rm "$official" ansible-galaxy collection list
# expected_id provient de la fiche de préparation de l’image approuvée.
EX294_EE_IMAGE="$official" EX294_EE_ID="$expected_id" bash projects/22-navigator-ee/solution/run-remote.sh ee preflight
```

## Comparer les résultats

Exportez `ANSIBLE_NAVIGATOR_CONFIG="$PWD/$p/solution/config/ansible-navigator.yml"`, puis utilisez `settings --effective -m stdout`, `images -m stdout --ce "$EX294_OCI_ENGINE"`, `collections -m stdout --ce "$EX294_OCI_ENGINE"` et `doc community.general.ini_file -m stdout --ce "$EX294_OCI_ENGINE"` avec `ansible-navigator`. La configuration active l’EE, sélectionne l’image locale et fixe `pull.policy: never`. `--ee false` bascule sur le venv. `--ee true` et `--eei` sélectionnent explicitement le conteneur et l’image.

Avec Docker 29.2.0, l’action `images` de Navigator 25.5.0 a levé `KeyError: 'tag'` sur la liste locale. `docker image inspect localhost/ex294-ee:2.16.15` a permis de lire l’image avec ce moteur. Distinguez une incompatibilité d’affichage d’une image réellement absente.

Comparez le `Core 2.16.15` des deux parcours. Le Python de l’EE est sous `/opt/ex294/bin`. Pour confirmer l’origine d’un plugin, repérez son entrée dans `collections`, sa version installée et sa documentation. Une collection visible depuis WSL peut être absente de l’image.

| Symptôme | Diagnostic à réaliser |
| --- | --- |
| Image absente | Interroger le moteur avec `image inspect` et revoir `--eei` et `--pp never`. |
| Module visible uniquement dans un environnement | Comparer `collections` puis `doc community.general.ini_file` dans chacun. Essayez le diagnostic avec `--senv ANSIBLE_COLLECTIONS_PATH=/missing` et `exec -- ansible-doc community.general.ini_file`. |
| Inventaire vide | Comparer `inventory --graph` et `run … --list-hosts`. Une commande peut finir avec le code 0 et les hôtes `(0)`. |
| Mauvaise configuration | Vérifier le fichier Navigator avec `settings --effective`, puis `config dump --only-changed` pour Core. Une valeur de mode invalide est refusée avant exécution. |
| Agent indisponible | Sur l’hôte, contrôler `ssh-add -l` et le socket. Dans l’EE, répéter `ssh-add -l` avec les montages de la correction. |
| Chemin absent dans l’EE | Vérifier le chemin **dans** le conteneur avec `exec -- test -r /workspace/probe.yml` et contrôler la source et la destination de `--eev`. |

Les [exercices autonomes](03-independent-exercises.md) donnent les preuves attendues. La [correction distante](solution/remote.md) montre le cycle sur les deux VM. [Configuration Navigator](https://docs.ansible.com/projects/navigator/settings/)
