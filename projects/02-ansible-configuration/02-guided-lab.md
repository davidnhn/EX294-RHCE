# TP · Observer l’inventaire avec Git et Navigator

## Comparer une sélection sans ouvrir SSH

Prédisez le résultat des motifs `managed`, `managed:&webservers` puis `managed:&webservers:!web02`. Depuis la racine, ajoutez chaque motif entre guillemets à `ansible -i inventories/lab/hosts.yml MOTIF --list-hosts`. Exécutez le même contrôle avec l’inventaire INI, puis trouvez la source de configuration avec `ansible --version`.

## Configurer le clone et Navigator

1. Dans VS Code connecté à `control`, ouvrez la racine du clone et installez l’extension Ansible côté distant. Activez le venv dans le terminal intégré. Ouvrez `ansible.cfg`, `ansible-navigator.yml` et `inventories/lab/hosts.yml`.

   ```bash
   ansible --version
   ansible-config dump --only-changed
   ansible-inventory --graph
   ansible-inventory --host web02
   ansible-inventory -i inventories/lab/hosts.ini --graph
   ansible 'managed:&webservers:!web02' --list-hosts
   ```

   La sélection demande l’intersection entre `managed` et `webservers`, puis retire `web02`. Les guillemets évitent que Bash interprète `&` et `!`.
2. Créez votre dépôt d’exercice local hors du clone principal. Exécutez les commandes Git depuis le terminal de VS Code sous votre identité personnelle. Vous pouvez utiliser une identité Git locale au clone si ce poste n’a pas encore de configuration.

   ```bash
   origin=$(mktemp -d)
   git clone --bare . "$origin"
   workspace=$(mktemp -d)
   git clone "$origin" "$workspace"
   cd "$workspace"
   git switch -c practice/inventory
   cp projects/02-ansible-configuration/starter/playbook.yml inventory-practice.yml
   ```

   Ouvrez ce clone avec VS Code. Complétez le playbook pour afficher `inventory_hostname` sur `localhost`. Relisez le diff depuis Source Control, puis indexez, commitez et poussez vers le dépôt local. Le dépôt bare joue le rôle de remote pour la séance hors ligne.

   ```bash
   ansible-playbook --syntax-check -i localhost, inventory-practice.yml
   git add inventory-practice.yml
   git diff --cached
   git commit -m 'Ajouter une démonstration d’inventaire local'
   git push -u origin practice/inventory
   git ls-remote origin refs/heads/practice/inventory
   ```
3. Revenez dans le clone principal. Comparez les sorties de Navigator et Core, puis trouvez une option du module `copy` qui permet le déploiement d’un contenu sans fichier source.

   ```bash
   ansible-navigator settings --effective -m stdout
   ansible-navigator inventory -i inventories/lab/hosts.yml --graph -m stdout
   ansible-navigator doc ansible.builtin.copy -m stdout
   ansible-doc -s ansible.builtin.copy
   ```

   Comparez les sorties au [résultat attendu](expected-outputs/inventory.txt) et lancez `bash projects/02-ansible-configuration/tests/check-inventory.sh`.
