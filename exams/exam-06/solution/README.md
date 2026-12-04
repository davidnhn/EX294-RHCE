# Corrigé · Contrôleur Aurore

Sur le contrôleur de séance, clonez le bare et créez `atelier/aurore`. Placez les exemples de `ansible.cfg` et `ansible-navigator.yml` à la racine du clone, et l’inventaire sous `inventories/aurore.yml`. Ajustez ses adresses à la fiche console. Pour reproduire la disposition de référence, placez `site.yml` sous `exams/exam-06/solution/` et recopiez les données remises sous `exams/exam-06/starter/dispatch.yml`. Le garde livré sous `lab/tasks` reste dans le clone. Créez `.lab` en mode 0700 pour les artefacts.

Installez l’archive approuvée avec `ansible-galaxy collection install --offline --no-deps -p ./collections /chemin/labops-training-1.0.0.tar.gz`. Confirmez sa version et ouvrez la documentation de `ansible.builtin.copy` et `ansible.builtin.stat` avec `ansible-navigator doc`. Un mode doit être traité comme une chaîne octale. `stat.stat.mode` permet de contrôler le résultat sur une VM. Vérifiez le contenu et l’absence du marqueur sur infra01 en plus de la syntaxe.

Générez une clé Ed25519 dans un répertoire privé hors clone. Comparez au préalable chaque empreinte console avec `ssh-keygen -lf` sur l’entrée approuvée. Depuis la connexion de bootstrap opérateur, exécutez [bootstrap.yml](bootstrap.yml) avec la clé publique dans `aurore_public_key` et `aurore_bootstrap_confirm=true`. Chargez la nouvelle clé dans un agent vierge et vérifiez la connexion et `id -u` avec élévation. Pour la preuve négative, utilisez un fichier `UserKnownHostsFile` vide distinct et une connexion batch avec `StrictHostKeyChecking=yes` et `GlobalKnownHostsFile=/dev/null`. Le fichier approuvé et l’accès opérateur restent utilisables.

```bash
ansible-config dump --only-changed
ansible-inventory --graph
ansible managed -m ansible.builtin.ping
ansible managed -b -m ansible.builtin.command -a 'id -u'
ansible-navigator inventory --graph
ansible-navigator settings --effective -m stdout
ansible-navigator run exams/exam-06/solution/site.yml -m stdout
```

Un inventaire vide en présence de fichiers valides peut venir du fichier de configuration réellement chargé. Changez l’origine de configuration dans un shell isolé et relevez `ansible --version` et `ansible-inventory --graph` avant et après. Une variante consiste à comparer deux copies du workspace, sans variable `ANSIBLE_CONFIG` héritée.

Pour la partie éditeur, utilisez le terminal intégré et relevez les réglages Navigator. Placez le [descripteur du Dev Container](devcontainer.json) sous `.devcontainer/devcontainer.json`. L’opérateur vérifie le tag et son reçu avant ouverture. Exécutez [runtime.yml](runtime.yml) dans le terminal du conteneur et montrez le workspace, l’utilisateur et la version. Le témoin CLI sert au diagnostic du runtime. La revue des opérations dans VS Code s’appuie sur l’interface observée.

Indexez les fichiers explicitement, contrôlez `git diff --cached --check` et le contenu du diff. Publiez depuis Source Control dans VS Code, puis vérifiez `git ls-remote origin refs/heads/atelier/aurore`. Clonez de nouveau la branche depuis le bare, installez l’archive locale et rejouez. L’UID de connexion, la présence de la clé dans l’agent et les versions dans l’artefact diagnostiquent les divergences entre données et runtime.

Les variantes admises comprennent INI ou YAML pour l’inventaire et différents placements des fichiers dans le clone. Le groupe de destination, le contrat des fichiers et les preuves de publication déterminent la note. Révisez [inventaire](../../../projects/02-ansible-configuration/README.md), [SSH](../../../projects/03-ssh-bootstrap/README.md), [Navigator](../../../projects/22-navigator-ee/README.md) et [Git et VS Code](../../../projects/23-git-vscode/README.md), puis refaites un clone neuf si le rejeu échoue.
