# Exercices autonomes

## E1 · Authentifier la VM et l’utilisateur

Vérifiez la clé d’hôte par console, puis connectez-vous vers une VM avec et sans la clé de pratique. Utilisez `BatchMode=yes` pour constater l’échec sans demande interactive. Expliquez l’emplacement de la clé privée, de la clé d’hôte connue et de la clé publique autorisée. Vérifiez `ssh-add -l`.

## E2 · Distinguer connexion et élévation

Lancez `id -un` avec `ansible.builtin.command` sans élévation puis avec `-b`. Faites la ligne de commande séparément sur un nœud. Répétez avec l’utilisateur opérateur et `--ask-become-pass`. Expliquez pourquoi `-u labadmin` ne suffit pas quand l’inventaire définit déjà `ansible_user`.

## E3 · Isoler l’absence de Python

Sur `web02`, forcez `-e ansible_python_interpreter=/usr/bin/python-inexistant` pour `ansible.builtin.ping`. Comparez avec `ansible.builtin.raw` et la commande `/usr/bin/python3 --version`. Retrouvez l’interpréteur normal sans toucher aux paquets système. Identifiez la différence avec une erreur `Permission denied (publickey)`.
