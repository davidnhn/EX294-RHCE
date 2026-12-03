# Fichiers et templates Jinja2

**Prérequis** — projets 04 à 06, listes, dictionnaires et chemins contrôleur/cible.

**Objectifs** — rendre un fichier complet, préserver les lignes hors périmètre et prouver le sens d’une collecte.

- **HIGH** — choix du module de fichier et rendu Jinja.
- **MEDIUM** — gestion de blocs et collecte multi-hôte.
- **LOW** — migration ponctuelle avec `replace`.

## Choisir la partie du fichier dont on est responsable

`file` gère l’existence et les attributs d’un chemin. `copy` livre des octets connus. `template` rend d’abord le `.j2` sur le contrôleur et compare le texte obtenu sur la cible. Pour une configuration gérée par plusieurs acteurs, `lineinfile` fixe une ligne repérée par `regexp` et `blockinfile` réserve une section entre marqueurs contenant `{mark}`. Une expression ancrée comme `^feature=` accepte la ligne avant et après correction. Un marqueur instable ou un motif qui ignore l’état final peut produire des doublons. `replace` convient à une migration précise, comme remplacer `class=previous` quand cette ancienne ligne existe encore.

Dans le [template du parc](solution/templates/catalog.txt.j2), `groups['webservers']` est une liste d’alias. `sort` produit une liste ordonnée. À chaque tour, `host` est une chaîne. `hostvars[host]` expose les variables de cet alias et `default('unassigned')` remplace une équipe absente. La ligne obtenue pour `web01` est `web=web01 team=operations`. La condition sur `group_names` utilise les groupes de la cible courante. `find` fournit une liste de dictionnaires sous `files`. `slurp` retourne le contenu encodé en base64 dans le résultat Ansible. `fetch` crée au contraire un fichier côté contrôleur. Avec `flat: false`, le chemin comporte l’alias pour éviter une collision.

`template` rend le fichier complet à partir de données Jinja2. Une boucle peut parcourir `groups['webservers']`, une condition peut dépendre de `group_names` et les filtres peuvent trier ou fournir une valeur de repli. `copy` copie du contenu déjà connu. Les deux modules comparent la destination au résultat voulu.

`lineinfile` gère une ligne dont l’expression doit reconnaître l’ancien et le nouvel état. `blockinfile` possède un bloc délimité par des marqueurs. `replace` convient à une migration des occurrences correspondantes. Quand le fichier entier est géré par un template, évitez de l’altérer plus tard avec un second outil. `stat` décrit un chemin, `find` énumère des candidats et `fetch` rapatrie un fichier sous le chemin de l’hôte.

[Templates et filtres dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_templating.html)
