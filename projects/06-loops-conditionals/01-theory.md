# Boucles, conditions et tentatives

`loop` reçoit une liste. Avec `dict2items`, chaque objet fournit `key` et `value`. `loop_control.loop_var` nomme l’élément et facilite les inclusions imbriquées. Un `register` associé à une boucle expose `results`, une liste de retours individuels, dont certains portent `skipped`. Une condition sous `when` s’écrit comme expression.

Pour une liste de paquets, transmettez directement la liste à DNF. Pour des fichiers dont le contenu dépend de chaque entrée, la boucle donne un appel par document. `until` réessaie la tâche qui a produit le résultat courant. Conservez un délai borné et un message exploitable en cas d’épuisement.

[Boucles dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_loops.html)
