# TP · Observer un rejeu, puis déployer sur deux hôtes

## Prédire la sérialisation des données

Avant le micro-TP, écrivez le JSON attendu pour `enabled`, `unknown` et les deux blocs. Comparez au message de sérialisation. Dans une copie du play, remplacez `>-` par `>` et prévoyez l’assertion qui doit échouer. Adaptez ensuite l’attendu au saut de ligne final et rejouez.

## Micro-TP local · Deux demandes identiques

Depuis la racine du dépôt avec le venv du parcours actif, ouvrez le [playbook local](micro-labs/playbook.yml). Il tourne sur `localhost` sans élévation de privilèges. `tempfile` crée un répertoire unique et `register` conserve son `path`. `block` regroupe les tâches qui utilisent ce chemin. `always` déclenche le nettoyage après leur exécution, y compris si une assertion du bloc échoue. Depuis WSL, indiquez `export ANSIBLE_CONFIG="$PWD/ansible.cfg"` avant les commandes.

1. Prédisez les types de `p04_micro_page`, `paragraphs` et `published`. Écrivez les deux lignes attendues du fichier. Prévoyez le résultat des deux tâches `copy` séparément.
2. Vérifiez le play et exécutez-le.

   ```bash
   ansible-playbook -i localhost, projects/04-yaml-first-playbooks/micro-labs/playbook.yml --syntax-check
   ansible-playbook -i localhost, projects/04-yaml-first-playbooks/micro-labs/playbook.yml --list-hosts
   ansible-playbook -i localhost, projects/04-yaml-first-playbooks/micro-labs/playbook.yml
   ```

3. Vérifiez les types `dict`, `list` et `bool`. Dans cet environnement, `AnsibleUnicode` désigne la chaîne de titre lue depuis YAML. Reliez `changed` sur la première copie à l’écriture du fichier et `ok` sur la seconde à la comparaison du contenu et du mode. `slurp` lit les octets et les renvoie encodés en base64, sous `content`. `b64decode` rend la chaîne `Première page\nBonjour\n`. L’assertion contrôle les deux drapeaux et cette chaîne.
4. Expliquez pourquoi le récapitulatif du **play entier** contient des changements. Il compte aussi la création et le nettoyage du répertoire. Relancer le play recommence avec une destination vierge. Sur les VM ci-dessous, les deux passages utilisent la même destination persistante.

Passez à l’[exercice A](03-independent-exercises.md) pour provoquer une dérive sur le fichier temporaire et tester sa correction. Le TP suivant utilise les VM RHEL 10 préparées par les projets 00 à 03.

## TP sur VM · Page et service Apache

Depuis la racine du dépôt sur `control`, activez le venv et vérifiez que la clé du projet 03 est disponible. Lisez d’abord le graphe et vérifiez la connexion sur le groupe web.

```bash
ansible webservers --list-hosts
ansible webservers -m ansible.builtin.ping
ansible web01 -m ansible.builtin.setup -a 'filter=ansible_distribution*'
ansible-doc -s ansible.builtin.copy
ansible-doc -s ansible.builtin.service
```

1. Sur une branche d’exercice, ouvrez [starter/site.yml](starter/site.yml). Le play cible `webservers`. Les pré-tâches vérifient le marqueur puis collectent les données système requises. Ajoutez une tâche qui assure la présence de `httpd`, avant les tâches qui utilisent son arborescence.
2. Déclarez dans le play la variable `lab_site_title`, par défaut `EX294 - Premier site`. Rendez une page texte dans `/var/www/html/index.html` avec `ansible.builtin.copy` et un bloc `content: |`. Utilisez les paramètres d’attributs pour obtenir `root:root` et `0644`. La réponse attendue contient `<h1>EX294 - Premier site</h1>` et `<p>Hôte : web01</p>`, avec l’alias réel sur chaque hôte.
3. Garantissez que `httpd` est démarré et activé au boot. Vérifiez la syntaxe, puis les cibles, avant le premier passage sur `web01`.

   ```bash
   ansible-playbook projects/04-yaml-first-playbooks/starter/site.yml --syntax-check
   ansible-playbook projects/04-yaml-first-playbooks/starter/site.yml --list-hosts
   ansible-playbook projects/04-yaml-first-playbooks/starter/site.yml --limit web01
   ansible-playbook projects/04-yaml-first-playbooks/tests/verify.yml --limit web01
   ```

4. Appliquez aux deux hôtes. Comparez au [corrigé commenté](solution/site.yml). Exécutez le [contrôle](tests/verify.yml). Il interroge le paquet, les attributs, systemd et le contenu HTTP sur chaque VM. Pour inspecter directement la réponse, lancez `curl -fsS http://127.0.0.1/` dans une session SSH sur chacun des nœuds. L’accès depuis une autre VM sera traité au projet pare-feu.
5. Exécutez la même solution une deuxième fois avec Navigator. Gardez le même inventaire et l’état initial du TP.

   ```bash
   ansible-navigator run projects/04-yaml-first-playbooks/solution/site.yml -m stdout
   bash projects/04-yaml-first-playbooks/tests/check-idempotence.sh
   ```

   Le script applique la solution deux fois puis exécute la validation indépendante. Pour évaluer votre propre playbook fournissez son chemin en premier argument. Comparez au [résultat attendu](expected-outputs/recap.txt).
