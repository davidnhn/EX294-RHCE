# Suivre la valeur d’une variable jusqu’au rapport

**Prérequis** — projets 02 et 04.

**Objectifs** — retracer une valeur de groupe à l’extra-var et prédire deux conditions à partir du type.

- **HIGH** — variables par hôte, facts et retours.
- **MEDIUM** — repli et recherche d’une valeur inattendue.
- **LOW** — types internes du moteur.

Pour expliquer une valeur dans un rapport, retrouvez sa source, l’hôte auquel elle appartient, le moment où elle apparaît et son type. Le [micro-TP](02-guided-lab.md) affiche ces étapes, puis compare le résultat à une lecture du système.

## Choisir une source et vérifier la priorité

Une variable d’inventaire décrit l’intention. Dans le micro-TP, `p05_tier` indique une catégorie. L’inventaire donne `groupe` au groupe `reporters`, puis `hote` à l’alias `report01`. Le play déclare une troisième valeur.

```yaml
vars:
  p05_tier: standard
```

`vars` contient ici un dictionnaire de variables du play. `ansible-inventory -i … --host report01` montre la valeur effective d’inventaire `hote`. Pendant le play, `debug` voit `standard`. Avec `-e 'p05_tier=reserve'`, il voit `reserve`. Dans cet exemple précis, la priorité va de la variable de groupe à celle d’hôte, à celle du play, puis à l’extra-var. `--limit` réduit les hôtes joués.

Le format de l’entrée change aussi son type.

| Saisie | Valeur | `type_debug` |
| --- | --- | --- |
| `p05_micro_enabled: false` dans YAML | Booléen faux | `bool` |
| `-e 'p05_micro_enabled=false'` | Chaîne `"false"` | `str` |
| `-e '{"p05_micro_enabled":false}'` | Booléen faux | `bool` |

Une chaîne non vide est vraie dans un test de vérité Jinja, même si son texte vaut `false`. Fournissez du JSON pour conserver le type ou testez explicitement le résultat d’une conversion adaptée, comme `p05_micro_enabled | bool` pour cette entrée. Le même piège existe avec `-e 'count=2'` et `-e '{"count":2}'`.

## Charger des données au bon moment

```yaml
vars_files:
  - vars/default-report.yml
tasks:
  - name: Charger les libellés
    ansible.builtin.include_vars:
      file: vars/labels.yml
      name: p05_labels
```

`vars_files` est une liste de fichiers chargés pour le play. Dans cet exemple, `p05_services` vaut `['sshd', 'chronyd']`. `include_vars` lit le fichier côté contrôleur à l’exécution de la tâche. `file` indique son chemin et `name` range le contenu dans un dictionnaire. Après la tâche, `p05_labels` vaut `{report: 'Inventaire EX294'}` et `p05_labels.report` est une chaîne. Omettre `name` ferait apparaître `report` directement dans les variables, avec un risque de collision. Lire `p05_labels.report` avant l’inclusion produit une variable indéfinie.

## Interroger le système et conserver le retour

Un fact est une observation. `ansible.builtin.setup` s’exécute sur l’hôte et le contrôleur range les données dans `ansible_facts`. L’option `filter: [ansible_kernel]` limite les clés renvoyées. La valeur se lit ensuite avec `ansible_facts.kernel`. Dans la solution sur VM, `gather_facts: true` déclenche `setup` avant les pré-tâches. Dans le micro-TP, `gather_facts: false` permet de choisir le moment de l’appel explicite.

Une commande native fournit une mesure indépendante. Ici, `uname -r` expose le noyau courant et ne modifie aucun état. `changed_when: false` décrit cette propriété. `register` conserve le dictionnaire du module pour l’hôte courant.

```yaml
- name: Lire le noyau
  ansible.builtin.command: uname -r
  changed_when: false
  register: kernel
```

| Accès | Exemple | Type ou sens |
| --- | --- | --- |
| `kernel` | `{rc: 0, stdout: '6.8.0', …}` | Dictionnaire de retour |
| `kernel.rc` | `0` | `int`. Code retour de la commande |
| `kernel.stdout` | `'6.8.0'` | Texte, affiché comme `AnsibleUnsafeText` avec Core 2.16.15. Ansible préserve ce texte de sortie d’une nouvelle évaluation comme modèle |
| `kernel.stdout_lines` | `['6.8.0']` | `list`. Une chaîne par ligne |
| `kernel.changed` | `false` | `bool`. Changement déclaré |
| `kernel.failed` | `false` | `bool`. Statut de la tâche exécutée. Une commande qui renvoie un code non nul échoue par défaut |

Ici `kernel` porte le résultat. Utiliser `kernel` à la place de `kernel.stdout` insérerait tout le dictionnaire. Une tâche écartée par `when` peut laisser un résultat avec `skipped` sans champ `stdout`. Vérifiez le statut ou la présence du champ avant de le lire.

`command` exécute un programme et transmet ses arguments. Pour `uname -r`, aucune expansion par un shell n’est nécessaire. `shell` interprète une ligne à travers le shell de la cible. Par exemple, `uname -r | cut -d- -f1` utilise un tube. Avec `command`, choisissez `argv: [uname, -r]` pour représenter explicitement une liste d’arguments, puis transformez `stdout` côté contrôleur si besoin. Recherchez les exemples avec `ansible-doc ansible.builtin.command` et `ansible-doc ansible.builtin.shell`. Pour confirmer la mesure, lancez `uname -r` dans le terminal qui correspond à la cible.

Le micro-TP déclare `p05_micro_version: "{{ p05_micro_kernel.stdout }}"` sous `vars`. Cette référence est évaluée lorsque `set_fact` en a besoin, après la commande. `set_fact` calcule alors la valeur côté contrôleur et l’associe à l’hôte courant. Une tâche suivante lit cette valeur déjà calculée. Chaque hôte garde son propre `register` et son propre `set_fact`.

## Suivre une référence et sérialiser le rapport

Dans le scénario réel, une machine d’infrastructure doit citer l’équipe du premier hôte web. Le micro-TP reproduit le problème avec deux alias. Cette expression se lit de l’intérieur vers l’extérieur.

```jinja2
{{ hostvars[groups['references'][0]]['web_team'] }}
```

| Étape | Valeur observée | Type |
| --- | --- | --- |
| `groups['references']` | `['reference01']` | Liste de noms d’hôtes |
| `groups['references'][0]` | `reference01` | Chaîne |
| `hostvars['reference01']` | Variables associées à cet alias | Dictionnaire accessible par clé |
| `hostvars['reference01']['web_team']` | `plateforme` | Chaîne |

`groups` et `hostvars` sont fournis par Ansible. Sous `--limit report01`, le contrôleur connaît encore l’inventaire de `reference01`. Des facts de cet alias nécessiteraient une collecte préalable ou un cache valide. `[0]` suppose un groupe existant et non vide. En dehors de cet inventaire fourni, utilisez par exemple `groups.get('references', [])` et vérifiez sa longueur avant d’indexer.

`set_fact` compose ensuite `p05_micro_report`, un dictionnaire qui contient notamment `services`, une liste. `to_nice_json` rend le dictionnaire en texte JSON et `from_json` lit le texte et restitue le dictionnaire. Dans Core 2.16.15, `type_debug` montre `NativeJinjaText` pour la sortie directe de `to_nice_json`. C’est une forme de texte utilisée par le rendu Ansible. La solution remet ce texte au module `copy`. Le module compare contenu et attributs de la destination sur la VM, et un deuxième passage avec les mêmes données doit conserver le fichier.

Le vérificateur repart du fichier sur la VM. Dans `p05_output.content | b64decode | from_json`, `slurp` a renvoyé du texte base64 sous `content`. `b64decode` restitue une chaîne JSON comme `{"node":"web01","services":["sshd","chronyd"]}`. `from_json` la convertit en dictionnaire dont `services` est une liste. C’est à ce moment que le test peut comparer les champs à de nouvelles observations. On peut contrôler le même fichier dans le terminal de la VM avec `python3 -m json.tool /var/tmp/ex294-05.json`.

## Retrouver la syntaxe hors ligne

```bash
ansible-doc -t keyword vars_files register
ansible-doc -s ansible.builtin.include_vars
ansible-doc ansible.builtin.setup
ansible-doc ansible.builtin.command
ansible-doc -s ansible.builtin.set_fact
ansible-doc -t filter ansible.builtin.type_debug ansible.builtin.to_nice_json ansible.builtin.from_json
```

Repérez `applies_to` pour savoir si un mot-clé relève du play ou de la tâche, `name` dans `include_vars` et `RETURN VALUES` dans `command`. Pour vérifier le type réel, placez temporairement `debug` juste avant le consommateur de la variable. [Les variables dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_variables.html)

## Prouver la priorité à plusieurs moments

`group_vars/reporters.yml` donne `groupe` et `host_vars/report01.yml` donne `hote`. La lecture `ansible-inventory --host report01` s’arrête à cette fusion. Pendant le play, `vars_files` charge `p05_scope_value: fichier`. L’affichage juste avant `set_fact` vaut `fichier`, puis `calcule` après cette tâche. Avec `-e p05_scope_value=reserve`, les deux affichages valent `reserve`. `set_fact` associe la valeur calculée à l’hôte courant. L’extra-var reste prioritaire lors de sa résolution.

| Entrée | Condition brute | Condition avec `bool` |
| --- | --- | --- |
| YAML ou JSON booléen `false` | écartée | écartée |
| CLI `p05_micro_enabled=false` | exécutée, chaîne non vide | écartée |
| JSON booléen `true` | exécutée | exécutée |

Le contrôleur décide avant d’exécuter la tâche. Le retour enregistré porte `skipped: true` lorsqu’elle est écartée. Inspectez `type_debug` puis le retour. Validez les valeurs admises à l’entrée avant conversion.

Avec `record: {items: [], team: null}`, `record['items']` lit la clé exacte. La notation pointée peut entrer en collision avec une méthode du dictionnaire. `record['team'] is defined` et `record['team'] is none` valent vrai. `record['zone'] | default('lab')` produit `lab`. Avec un seul argument, `default` remplace une valeur indéfinie. `default('lab', true)` remplace également les valeurs fausses ou vides.
