# Corrigé

E1. `hosts.yml` utilise `children` pour la relation de groupe et `hosts` pour les membres. `hosts.ini` combine des sections `[groupe]` et `[groupe:children]`. Les deux chargent les variables voisines. `web02` affiche `web_team: platform`. Le pattern `managed:!webservers` sélectionne seulement `infra01`. Pour varier le port, placez votre inventaire d’exercice dans un dossier séparé et faites de `ansible_port` une variable de l’hôte.

E2. La variable d’environnement `ANSIBLE_CONFIG` sélectionne explicitement un fichier. `ansible-config dump --only-changed` donne l’origine de chaque modification. Utilisez `unset ANSIBLE_CONFIG` après le test et contrôlez à nouveau le fichier chargé.

E3. Navigator lit le fichier du projet quand vous vous placez à sa racine. `inventory --graph` montre les groupes. `doc ansible.builtin.copy` décrit `content`, `dest` et `mode`. Le [playbook local](playbook.yml) affiche `localhost` avec la variable magique. La solution du [projet 04](../../04-yaml-first-playbooks/solution/site.yml) utilise `copy` avec ces options, sur les VM web.
