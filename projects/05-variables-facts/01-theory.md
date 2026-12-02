# Variables, facts et résultats

Une variable d’inventaire décrit l’intention. Un fact décrit une observation. `register` donne un dictionnaire de retour par hôte, tandis que `set_fact` construit une valeur pendant le play. `vars_files` charge des données à l’échelle du play et `include_vars` permet de nommer le dictionnaire chargé au point d’exécution. Dans `hostvars`, l’inventaire d’un autre hôte est disponible. L’accès à ses facts suppose une collecte ou un cache valide.

Testez la précédence avec une même clé au niveau du groupe et dans le play. Une extra-var passe en tête des variables. `type_debug` expose le type réel. En CLI, `-e 'count=2'` fournit une chaîne. `-e '{"count":2}'` fournit un nombre.

[Variables dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_variables.html)
