# Correction · Déployer et vérifier depuis deux runtimes

Le [déploiement](remote.yml) maintient un fichier `/var/tmp/ex294-22-runtime.txt` propre à chaque web. Il rend le numéro de version et l’alias dans le contrôleur, puis `copy` compare les octets et les droits sur la VM. Le [contrôle](../tests/remote.yml) observe le mode, le propriétaire, le type et les octets effectifs. Les deux plays exécutent le garde du laboratoire.

```mermaid
flowchart LR
    K["Clé privée protégée sur control"] --> A["Agent SSH dédié"]
    A -->|"Socket seul"| E["Core dans l’EE"]
    H["Empreintes vérifiées par console"] -->|"known_hosts monté ro"| E
    S["Copie du play, inventaire et garde"] -->|"/workspace monté ro"| E
    E -->|"Clé d’hôte vérifiée, signature par agent"| V["web01 et web02"]
```

Depuis `control`, vérifiez la confiance SSH selon le projet 03. Préparez un fichier `EX294_KNOWN_HOSTS` avec les empreintes confirmées des deux adresses privées. Le script contrôle leur présence. Il ne collecte pas de clés sur le réseau. Dans un shell dédié à ce TP, créez un agent dont le dossier ne contient que son socket.

```bash
p=projects/22-navigator-ee
export EX294_KNOWN_HOSTS="$HOME/.ssh/known_hosts"
export EX294_OCI_ENGINE=podman               # docker si disponible sur ce contrôleur.
agent_dir=$(mktemp -d)
eval "$(ssh-agent -s -a "$agent_dir/socket")"
trap 'ssh-agent -k >/dev/null; rmdir -- "$agent_dir"' EXIT
ssh-add "$HOME/.ssh/ex294_automation"
ssh-add -l

bash "$p/solution/run-remote.sh" native preflight
bash "$p/solution/run-remote.sh" ee preflight
bash "$p/solution/run-remote.sh" native converge
bash "$p/solution/run-remote.sh" ee converge
```

La [commande de correction](run-remote.sh) liste les cibles et lance le module `ping` avant la convergence. En mode EE, `Navigator exec` exécute le même contrôle de convergence **dans** l’image. Avant chaque appel, `image inspect` compare l’identifiant local avec `ee-image.txt`, ou avec `EX294_EE_ID` pour une image approuvée différente. Le script monte en lecture seule les fichiers d’inventaire explicitement sélectionnés, les entrées du play et les seules lignes de `known_hosts` qui correspondent aux deux adresses. L’option Podman `:Z` s’applique aux copies temporaires sur SELinux enforcing.

Runner monte automatiquement le répertoire courant en écriture. Pour `exec`, c’est un dossier temporaire vide, distinct de la copie en lecture seule sous `/workspace`. Runner dispose également de son espace temporaire sous `/runner`. L’agent est accessible depuis un dossier qui ne contient que son socket. Le `HOME` temporaire écarte le montage automatique du dossier `~/.ssh` de l’utilisateur. `StrictHostKeyChecking=yes`, `ANSIBLE_HOST_KEY_CHECKING=True` et `BatchMode=yes` imposent la vérification d’hôte et l’authentification sans invite.

Au second passage du mode natif, puis au premier passage de l’EE sur le même état, attendez `changed=0` sur les deux hôtes. Choisissez ensuite `EX294_SITE_RELEASE=atelier-v2` et lancez la convergence en EE pour vérifier sa capacité à effectuer la transition. Comparer les sorties demande les mêmes cibles, le même fichier et la même version. Pour chaque runtime, le script vérifie les récapitulatifs et lance la preuve indépendante. Depuis une console de VM, `stat -c '%u:%g %a' /var/tmp/ex294-22-runtime.txt` doit rendre `0:0 644` et le texte du fichier donne l’alias et la version attendus.

Si l’agent répond sur le poste mais échoue dans le conteneur, comparez l’UID effectif, le propriétaire du socket et les paramètres du moteur. L’image pédagogique utilise l’UID 1000. Podman utilise `--userns=keep-id` dans la correction. Depuis WSL, vérifiez séparément que la route depuis l’EE rejoint le réseau privé des VM. Le [test SSH OCI](check-ee-ssh.sh) utilise un serveur OpenSSH et un agent synthétiques sur une boucle locale isolée.

Quittez le shell de séance pour arrêter son agent. Le [journal](../../../docs/validation.md) sépare l’observation des montages du résultat SSH sur VM.

### Refaire la fixture SSH de test

Préparez l’image dans le moteur Docker isolé de validation, en ligne, depuis l’EE dont vous avez vérifié le reçu. Le test démarre ensuite avec `--network none`. L’image ne contient aucune clé de séance. Le script génère les clés au lancement dans un dossier privé temporaire.

```bash
export EX294_OCI_ENGINE=docker
bash projects/22-navigator-ee/solution/assert-ee-image.sh
fixture_context=$(mktemp -d)
cat > "$fixture_context/Dockerfile" <<'EOF'
FROM localhost/ex294-ee:2.16.15
USER root
ARG SSHD_RPM
RUN test -n "$SSHD_RPM" && dnf -y --setopt=gpgcheck=1 install "$SSHD_RPM" && dnf clean all
EOF
docker build --pull=false --network host \
    --build-arg SSHD_RPM=openssh-server-9.9p1-17.el9_9.x86_64 \
    -t localhost/ex294-sshd-test:5 "$fixture_context"
docker run --rm --pull=never --network none localhost/ex294-sshd-test:5 rpm -q openssh-server
bash projects/22-navigator-ee/solution/check-ee-ssh.sh localhost/ex294-sshd-test:5
```

Le RPM indiqué est celui du test WSL. Utilisez un instantané UBI approuvé qui le fournit, ou consignez le NEVRA et l’identifiant OCI de la nouvelle fixture si vous changez de version. Les résultats attendus sont une session avec l’agent, un rejet sur empreinte d’hôte incorrecte et un rejet sans agent.
