# Fichiers et templates Jinja2

`template` rend le fichier complet à partir de données Jinja2. Une boucle peut parcourir `groups['webservers']`, une condition peut dépendre de `group_names` et les filtres peuvent trier ou fournir une valeur de repli. `copy` copie du contenu déjà connu. Les deux modules comparent la destination au résultat voulu.

`lineinfile` gère une ligne dont l’expression doit reconnaître l’ancien et le nouvel état. `blockinfile` possède un bloc délimité par des marqueurs. `replace` convient à une migration des occurrences correspondantes. Quand le fichier entier est géré par un template, évitez de l’altérer plus tard avec un second outil. `stat` décrit un chemin, `find` énumère des candidats et `fetch` rapatrie un fichier sous le chemin de l’hôte.

[Templates et filtres dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_templating.html)
