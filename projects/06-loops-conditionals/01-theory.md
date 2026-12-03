# Appliquer une tâche aux bons éléments et au bon moment

**Prérequis** — projet 05, types et retours.

**Objectifs** — prévoir le filtrage, prouver les éléments exécutés et observer un succès après relances.

- **HIGH** — boucles, listes de conditions et résultats par élément.
- **MEDIUM** — composition de filtres et attente bornée.
- **LOW** — ordre des opérations ensemblistes.

Le [micro-TP](02-guided-lab.md) part d’une liste de noms, passe à des objets, observe les retours des tâches et termine par une attente. Sur papier, notez pour chaque étape l’unité traitée et la forme des données.

## Répéter une action sur une liste

Pour afficher deux contrôles avec le même format, placez la liste sous `loop`. Ansible l’évalue sur le contrôleur pour l’hôte courant. À chaque itération, `item` reçoit une valeur.

```yaml
- name: Afficher les contrôles
  ansible.builtin.debug:
    msg: "{{ item }}"
  loop:
    - os
    - network
```

Le résultat comporte deux lignes par hôte, `os` et `network`. La liste est de type `list` et chaque `item` est une chaîne. Si le module accepte plusieurs éléments naturellement, utilisez cette capacité. `dnf` accepte une liste dans `name` et peut résoudre les paquets en une transaction. Une boucle convient quand chaque fichier nécessite un chemin et un contenu propres.

## Donner un nom et un périmètre à chaque élément

Cette fois, chaque contrôle porte une catégorie.

```yaml
p06_micro_checks:
  os: core
  network: core
  frontend: web
```

`dict2items` transforme ce `dict` en `list`. Chaque élément est un `dict` avec deux clés. Le résultat intermédiaire vaut exactement ceci.

```yaml
- key: os
  value: core
- key: network
  value: core
- key: frontend
  value: web
```

```yaml
loop: "{{ p06_micro_checks | dict2items }}"
loop_control:
  loop_var: check_item
  label: "{{ check_item.key }}"
when: check_item.value == 'core' or 'micro_web' in group_names
register: p06_micro_results
```

- `loop_var` remplace le nom `item` par `check_item`. Un nom distinct évite les collisions dans des boucles d’inclusions imbriquées.
- `label` affiche la clé dans la sortie et laisse l’objet entier dans les données.
- `when` est une expression évaluée sur le contrôleur à chaque couple hôte et élément. `group_names` est la liste des groupes de l’hôte courant. Pour `frontend`, la première comparaison est fausse. La seconde vaut vrai sur `micro-web01` et faux sur `micro-infra01`.
- `register` conserve le résultat global de la boucle dans un dictionnaire. Le code du module s’exécute sur la cible lorsqu’un élément est retenu. Une entrée écartée figure tout de même dans la liste des résultats.

Passer le dictionnaire brut à `loop` provoque une erreur de type. Un nom de groupe mal orthographié dans `when` peut laisser passer la syntaxe mais omettre toutes les tâches concernées. Lisez `group_names` et le récapitulatif par hôte. Protégez un champ optionnel avec `is defined` ou avec `default`, à condition que l’absence ait une signification dans votre scénario.

## Filtrer le résultat sans perdre le fil

Le micro-TP appelle `printf` via `command` pour obtenir un vrai `stdout` et un code retour. La commande lit les arguments et n’écrit aucun fichier, d’où `changed_when: false`. Voici une projection sur quelques champs du résultat de `micro-infra01`.

```yaml
changed: false
results:
  - check_item: {key: os, value: core}
    stdout: os
    changed: false
  - check_item: {key: network, value: core}
    stdout: network
    changed: false
  - check_item: {key: frontend, value: web}
    skipped: true
    changed: false
```

La solution sur VM résume les éléments exécutés avec cette expression.

```jinja2
{{ p06_files.results | rejectattr('skipped', 'defined') | map(attribute='check_item.key') | list }}
```

| Étape | Diagnostic sur l’hôte infrastructure |
| --- | --- |
| `p06_files` puis `.results` | Un `dict` enveloppe une `list` de trois dictionnaires. |
| `rejectattr('skipped', 'defined')` | Conserve les objets complets de `os` et `network`. Pour ces retours Core 2.16, les objets exécutés omettent `skipped` et l’objet écarté porte `skipped: true`. |
| `map(attribute='check_item.key')` | Pour chaque objet conservé, lit `check_item` puis sa chaîne `key`. La séquence contient désormais les noms. |
| `list` | Matérialise la séquence sous forme `['os', 'network']`. Sur l’hôte web, on obtient `['os', 'network', 'frontend']`. |

Dans le micro-TP, `set_fact` matérialise également le résultat juste après `rejectattr` pour permettre de l’inspecter avant `map`. Appliquer `map(attribute='stdout')` avant d’écarter les éléments sautés exposerait des valeurs indéfinies. Le critère `defined` teste la présence du champ. Si une autre source fournit `skipped: false`, ce critère écarte aussi cette entrée. Choisissez le filtre à partir de la structure effectivement observée. La liste des tâches exécutées prouve la sélection. `changed` ou une vérification d’état répondent à la question du changement.

Sur les VM, le [vérificateur](tests/verify.yml) refait une lecture avec `find`. `p06_observed.files` est une liste de dictionnaires. `map(attribute='path')` en extrait des chemins comme `/var/tmp/ex294-06/os.ready`. `map('basename')` les réduit aux noms comme `os.ready`. Enfin, `sort` produit une liste ordonnée, par exemple `['network.ready', 'os.ready']` sur l’infrastructure. On peut donc comparer exactement les noms sans dépendre de l’ordre de parcours du répertoire. `slurp` lit ensuite chaque fichier. Pour comparer à la valeur attendue `core`, `b64decode` donne `core\n` puis `trim` retire le saut de ligne.

## Attendre une condition qui peut devenir vraie

Un fichier marqueur peut arriver après le début du play. `until` permet de réexécuter la même tâche tant que l’observation requise manque.

```yaml
- name: Attendre le fichier témoin
  ansible.builtin.stat:
    path: "{{ p06_micro_probe }}"
  register: p06_micro_state
  until: p06_micro_state.stat.exists | default(false)
  retries: 2
  delay: 0
```

`stat` lit l’état de la cible. Après chaque lecture, le contrôleur rend le résultat courant disponible par `register`, puis évalue `until`. Avec le fichier livré, `exists` vaut `true` et le play continue dès la première lecture. Avec un chemin absent, `stat.exists` vaut `false`, les relances s’épuisent et la tâche échoue. Sous Core 2.16.15, `retries: 2` autorise deux relances après la première exécution. Le retour d’échec observé affiche `attempts: 2`. Pour suivre l’exécution, lisez aussi les deux messages `FAILED - RETRYING`. `delay` fixe l’attente en secondes entre essais. Le cas local utilise zéro, la solution sur VM attend une seconde.

Une condition qui ne peut jamais devenir vraie épuise les relances. Un problème SSH donne `unreachable` et aucune lecture de `stat` à examiner. Distinguez l’état du fichier, le succès du module et le succès de l’attente.

## Retrouver la syntaxe hors ligne

```bash
ansible-doc -t keyword loop loop_control when register until retries delay
ansible-doc -t filter ansible.builtin.dict2items
python -m pydoc jinja2.filters.sync_do_rejectattr
python -m pydoc jinja2.filters.sync_do_map
ansible-doc ansible.builtin.stat
ansible-doc -s ansible.builtin.find
```

`rejectattr` et `map` sont des filtres Jinja. Avec le venv actif, `pydoc` affiche la documentation incluse dans l’installation de Jinja. Cherchez `RETURN VALUES` puis `exists` dans `stat`. Comparez les champs du dictionnaire avec la valeur complète du `register` de la boucle. [Les boucles dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_loops.html)

## Calculer une condition puis suivre un pipeline

`and` impose les deux tests, `or` permet l’une des branches et `not` inverse un test. `not` lie plus fort que `and`, qui lie plus fort que `or`. Rendez le groupement lisible avec `category == 'core' or (category == 'web' and enabled)`. Une liste YAML sous `when` combine les entrées par `and`. Dans `item.enabled is defined and item.enabled`, le court-circuit de `and` protège la lecture.

La liste d’objets dans la démonstration porte `network/core`, `os/core`, `frontend/web` et de nouveau `os/core`. La liste extérieure est une `list` et chaque objet est un `dict`.

| Transformation | Valeur intermédiaire |
| --- | --- |
| `selectattr('tier', 'equalto', 'core')` puis `list` | trois objets complets `network`, `os`, `os` |
| `map(attribute='name')` puis `list` | `['network', 'os', 'os']` |
| `sort` | liste triée, ici de même ordre |
| `unique` puis `list` | `['network', 'os']` |
| `difference(['network'])` puis `sort` | `['os']`. L’ordre brut de la différence peut varier |
| `length` | `2` sur la liste unique, de type entier |

`rejectattr('tier', 'equalto', 'web')` écarte ici `frontend`. Sur la première ligne, `weight` vaut la chaîne `'2'` et `int` produit l’entier `2`. La deuxième ligne n’a pas `enabled`. `default(false)` donne le booléen faux puis `bool` le conserve. Sur `frontend`, `bool` transforme la chaîne `'false'` en faux.

Dans le [play de transition](micro-labs/transition.yml), chaque appel incrémente un compteur temporaire et expose son nombre en chaîne sous `stdout`. La conversion en entier précède la comparaison. Les observations `1` et `2` entraînent des relances, puis `3` permet au play de continuer. `slurp` lit aussi le compteur. En production, la sonde observe généralement un producteur distinct. Ici, l’incrément est volontairement déclaré comme changement.
