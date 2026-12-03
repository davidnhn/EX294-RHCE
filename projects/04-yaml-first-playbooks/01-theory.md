# Du YAML à l’état souhaité

**Prérequis** — projets 02 et 03, ou un contrôleur Linux seul pour le micro-TP.

**Objectifs** — identifier les types YAML rendus et obtenir une copie locale qui converge.

- **HIGH** — structure d’un play et état souhaité.
- **MEDIUM** — diagnostic des types.
- **LOW** — choix du style de bloc selon les sauts de ligne.

À la fin de ce cours, vous pourrez lire un playbook, prévoir où chaque action s’exécute et expliquer pourquoi une deuxième application peut se terminer avec `changed=0`. Le [micro-TP](02-guided-lab.md) met ces hypothèses à l’épreuve sans VM.

## Choisir une cible et décrire une tâche

Pour répondre à « ce chemin existe-t-il sur web01 ? », une invocation ad hoc suffit. Depuis le contrôleur du laboratoire, `ansible web01 -m ansible.builtin.stat -a 'path=/var/www/html/index.html'` exécute `stat` sur `web01`. Le retour contient un booléen `stat.exists`. Pour refaire plusieurs actions dans le même ordre, enregistrez-les dans un playbook.

```yaml
---
- name: Lire un chemin de manière reproductible
  hosts: web01
  gather_facts: false
  tasks:
    - name: Lire les attributs de la page
      ansible.builtin.stat:
        path: /var/www/html/index.html
      register: page

    - name: Afficher le résultat
      ansible.builtin.debug:
        msg: "exists={{ page.stat.exists }}"
```

| Écriture | Signification et type |
| --- | --- |
| `---` | Marque le début du document YAML. |
| `- name: …` | Le tiret ajoute un élément à une liste. À la racine, la liste contient des plays. Sous `tasks`, elle contient des tâches. `name` est une chaîne affichée pendant l’exécution. |
| `hosts: web01` | Le pattern sélectionne l’alias dans l’inventaire. `--limit` peut réduire cette sélection. |
| `gather_facts: false` | Désactive la collecte automatique au début du play. `false` est un booléen YAML. |
| `ansible.builtin.stat:` | Le nom complet du module inclut sa collection. Le dictionnaire indenté sous cette clé contient les arguments du module. |
| `register: page` | Conserve le dictionnaire renvoyé pour l’hôte courant. `page.stat` est un sous-dictionnaire. |
| `msg: "exists={{ page.stat.exists }}"` | Le contrôleur lit le booléen et l’interpole dans une chaîne. Si le fichier est présent, le message vaut `exists=True`. |

Placez `register` au même niveau que le nom du module. S’il est indenté sous `ansible.builtin.stat`, Ansible l’interprète comme un argument de `stat`. Un alignement incohérent peut empêcher la lecture YAML. Vérifiez ensuite que le module existe et que les hôtes sélectionnés sont ceux que vous avez prévus.

## Passer du YAML au contenu d’un fichier

Une variable permet de réutiliser un titre dans plusieurs tâches. Un dictionnaire permet de regrouper les réglages. Dans l’exemple local, `p04_micro_page` est un `dict`, `title` est une chaîne, `paragraphs` est une `list` de deux chaînes et `published` est un `bool`. Dans `p04_micro_page.paragraphs[0]`, l’index `0` sélectionne la première chaîne, `Bonjour`.

```yaml
ansible.builtin.copy:
  dest: "{{ p04_micro_dir.path }}/index.txt"
  mode: '0644'
  content: |
    {{ p04_micro_page.title }}
    {{ p04_micro_page.paragraphs[0] }}
```

- `dest` désigne le fichier de destination sur l’hôte ciblé. Entourez la valeur de guillemets quand elle commence par `{{` pour que le parseur YAML la traite comme une chaîne.
- `mode: '0644'` transmet les permissions sous forme de chaîne. Les guillemets évitent que la lecture YAML transforme cette notation en entier.
- `|` après `content:` ouvre un bloc littéral YAML. YAML conserve ici les deux lignes et le retour final. À l’exécution de la tâche, Jinja remplace les expressions. Le fichier contient alors `Première page\nBonjour\n`, où chaque `\n` représente un saut de ligne.
- Dans le site Apache, `{{ lab_site_title | e }}` transforme par exemple la chaîne `R&D` en texte HTML `R&amp;D`. À l’intérieur de Jinja, `|` enchaîne un filtre. Dans `when: ansible_facts.os_family == 'RedHat'`, Ansible attend déjà une expression. L’écriture directe évite une interpolation superflue.

| Moment | Contrôleur | Hôte ciblé |
| --- | --- | --- |
| Préparation | Lit YAML et l’inventaire, résout `hosts` et `--limit`. | Attend la connexion si la tâche la nécessite. |
| Exécution par hôte | Résout les variables, rend les arguments et évalue `when`. | Exécute les opérations qui concernent son état. `stat` lit son système de fichiers, `copy` contrôle et applique la destination, `dnf` consulte son état RPM. |
| Retour | Conserve le résultat, choisit la tâche suivante et affiche le résumé. `debug` affiche les données côté contrôleur. | Renvoie des informations, notamment `changed` ou une erreur du module. |

Avec `connection: local`, les deux rôles utilisent la même machine. Le [TP sur VM](02-guided-lab.md) reprend cette distinction avec SSH. Dans ce TP, `become: true` demande une élévation de privilèges sur les cibles et le garde passe avant les écritures. L’appel explicite à `setup` vient après le garde. Son `filter` sélectionne les clés renvoyées.

Le garde est un fichier de tâches réutilisé avec `ansible.builtin.import_tasks` sous `pre_tasks`. L’import est statique. Ansible intègre ces tâches à la lecture du playbook et les exécute à leur place dans le play. `ansible.builtin.include_tasks` charge les tâches pendant l’exécution et peut choisir le fichier à partir de données alors disponibles. Retrouvez les exemples des deux actions avec `ansible-doc ansible.builtin.import_tasks` et `ansible-doc ansible.builtin.include_tasks`.

## Lire le changement et vérifier l’idempotence

Une tâche idempotente ramène la ressource à un état souhaité. Lorsque l’état de départ satisfait déjà la même demande, la tâche peut réussir sans action supplémentaire.

| Demande | État observé | Résultat attendu |
| --- | --- | --- |
| `copy` avec le même contenu et mode `'0644'` | Fichier absent | `changed: true`. Le fichier est créé. |
| Même `copy` | Contenu et mode conformes | `changed: false`. |
| `dnf`, `state: present` | Paquet installé | `changed: false`. La demande porte sur la présence. |
| `service`, `state: started` et `enabled: true` | Service actif mais désactivé au boot | `changed: true` après activation au démarrage. |
| `service`, `state: restarted` | Service actif | Redémarrage demandé à chaque exécution, donc `changed`. |
| `service`, `state: reloaded` | Service actif et compatible avec le rechargement | Rechargement demandé à chaque exécution, donc `changed`. |

`state` agit sur l’état courant. `enabled` configure le démarrage futur. Un service arrêté peut donc rester activé au boot. Le vérificateur de la VM interroge séparément `systemctl is-active` et `systemctl is-enabled`.

Choisissez le module selon la preuve dont vous avez besoin. `dnf` avec `state: present` compare l’état des paquets et produit un résultat de changement. Dans le vérificateur, `command: rpm -q httpd` fait une lecture indépendante par le code retour. Pour une page de deux lignes, `copy.content` convient. Un fichier Jinja dédié devient plus lisible lorsque la page grandit. Avec `ansible.builtin.template`, `src` désigne le fichier `.j2` sur le contrôleur, le rendu a lieu côté contrôleur et `dest` désigne le chemin sur la cible. Comparez les paramètres avec `ansible-doc -s ansible.builtin.dnf` et `ansible-doc -s ansible.builtin.template`.

`ok` signale une tâche réussie sans changement déclaré. `skipped` indique qu’une condition ou le mode de vérification a écarté la tâche. `unreachable` signale un problème de connexion. `failed` signale une erreur d’exécution ou une condition d’échec. `changed_when` ajuste le résultat déclaré. Le réserver par exemple à une commande de lecture dont on connaît l’effet. Changer ce drapeau sur une commande d’écriture masquerait l’action lors d’un rejeu.

Sur les VM préparées, `--check --diff` aide à prévoir les changements des modules compatibles. Une simulation peut laisser un paquet absent et faire échouer une tâche qui dépend de son arborescence. Pour conclure, vérifiez l’état réel avec une lecture indépendante, puis rejouez le même playbook avec les mêmes entrées et les mêmes cibles.

## Retrouver la syntaxe hors ligne

```bash
ansible-doc -s ansible.builtin.stat
ansible-doc ansible.builtin.stat
ansible-doc -s ansible.builtin.copy
ansible-doc -s ansible.builtin.service
ansible-doc -t keyword hosts
ansible-doc -t keyword become
```

Dans la version complète de `stat`, cherchez `RETURN VALUES` puis `exists`. Pour `service`, comparez les valeurs de `state` et l’option `enabled`. Les entrées `--syntax-check` et `--list-hosts` dans `ansible-playbook --help` aident à séparer contrôle du document, sélection d’hôtes et exécution.

Poursuivez avec le [micro-TP guidé](02-guided-lab.md), puis les [exercices autonomes](03-independent-exercises.md).

## Vérifier ce que YAML a transmis

Dans le [micro-TP](micro-labs/playbook.yml), `debug` sérialise avec `to_json` pour rendre les types visibles. L’assertion contrôle les valeurs d’origine.

| Entrée YAML | Valeur JSON | Type |
| --- | --- | --- |
| `count: 2` et `quoted_count: '2'` | `2` et `"2"` | entier et chaîne |
| `enabled: false` et `quoted_enabled: 'false'` | `false` et `"false"` | booléen et chaîne |
| `unknown: null` | `null` | valeur nulle pour une clé présente |
| `empty_list: []` et `empty_mapping: {}` | `[]` et `{}` | liste et dictionnaire vides |

Une liste ordonne ses éléments (tirets ou `[...]`). Un dictionnaire les désigne par clé (`clé: valeur` ou `{clé: valeur}`). `published: true` donne un booléen. Gardez les chaînes ambiguës entre guillemets, par exemple un mode `'0644'`.

Avec deux lignes `alpha` et `beta`, `literal: |` rend `"alpha\nbeta\n"`. `folded: >-` rend `"alpha beta"`. `>` replie les lignes ordinaires séparées par un saut simple. `-` retire le saut final. Une ligne vide intérieure ou davantage d’indentation modifie ce repli.
