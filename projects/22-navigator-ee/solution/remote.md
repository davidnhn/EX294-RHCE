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

La [commande de correction](run-remote.sh) liste les cibles et lance le module `ping` avant la convergence. En mode EE, `Navigator exec` exécute le même contrôle de convergence **dans** l’image. Le script copie uniquement les entrées nécessaires et fixe `ANSIBLE_CONFIG=/workspace/ansible.cfg` pour conserver le même périmètre. `--eev` monte la copie du projet et le fichier d’empreintes en lecture seule. La copie temporaire permet l’option Podman `:Z` sur SELinux enforcing. L’agent est reconnu par Runner. Le script isole le `HOME` du frontend afin d’écarter le montage automatique du dossier `~/.ssh` de l’utilisateur. `StrictHostKeyChecking=yes` et `ANSIBLE_HOST_KEY_CHECKING=True` sont explicites, et `BatchMode=yes` écarte les invites de mot de passe.

Au second passage du mode natif, puis au premier passage de l’EE sur le même état, attendez `changed=0` sur les deux hôtes. Choisissez ensuite `EX294_SITE_RELEASE=atelier-v2` et lancez la convergence en EE pour vérifier sa capacité à effectuer la transition. Comparer les sorties demande les mêmes cibles, le même fichier et la même version. Pour chaque runtime, le script vérifie les récapitulatifs et lance la preuve indépendante. Depuis une console de VM, `stat -c '%u:%g %a' /var/tmp/ex294-22-runtime.txt` doit rendre `0:0 644` et le texte du fichier donne l’alias et la version attendus.

Si l’agent répond sur le poste mais échoue dans le conteneur, comparez l’UID effectif, le propriétaire du socket et les paramètres du moteur. L’image pédagogique utilise l’UID 1000. Podman utilise `--userns=keep-id` dans la correction. Depuis WSL, vérifiez séparément que la route depuis l’EE rejoint le réseau privé des VM. Le micro-TP `check-ee.sh` teste un socket et un fichier d’empreintes synthétiques sans établir de session distante.

Quittez le shell de séance pour arrêter son agent. Le [journal](../../../docs/validation.md) sépare l’observation des montages du résultat SSH sur VM.
