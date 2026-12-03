# Exercices autonomes

## S · Écrire un play d’observation après le bootstrap

Depuis un playbook vide à la racine du dépôt, vérifiez sur `web01` l’identité du laboratoire, l’utilisateur connecté et l’UID avec élévation. Les preuves attendues sont le garde réussi, `automation`, `0`, puis `changed=0`. La politique sudo, les clés et leur confiance restent celles du TP.

1. Mesurez les deux identités avec une lecture d’état, après le garde du laboratoire.
2. Séparez le résultat de connexion du résultat de la tâche qui élève le processus.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Authentifier la VM et l’utilisateur

Vérifiez la clé d’hôte par console, puis connectez-vous vers une VM avec et sans la clé de pratique. Utilisez `BatchMode=yes` pour constater l’échec sans demande interactive. Expliquez l’emplacement de la clé privée, de la clé d’hôte connue et de la clé publique autorisée. Vérifiez `ssh-add -l`.

## E2 · Distinguer connexion et élévation

Lancez `id -un` avec `ansible.builtin.command` sans élévation puis avec `-b`. Faites la ligne de commande séparément sur un nœud. Répétez avec l’utilisateur opérateur et `--ask-become-pass`. Expliquez pourquoi `-u labadmin` ne suffit pas quand l’inventaire définit déjà `ansible_user`.

## E3 · Isoler l’absence de Python

Sur `web02`, forcez `-e ansible_python_interpreter=/usr/bin/python-inexistant` pour `ansible.builtin.ping`. Comparez avec `ansible.builtin.raw` et la commande `/usr/bin/python3 --version`. Retrouvez l’interpréteur normal sans toucher aux paquets système. Identifiez la différence avec une erreur `Permission denied (publickey)`.
