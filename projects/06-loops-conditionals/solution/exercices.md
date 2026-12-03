# Corrections des exercices du projet 06

Revenez aux [énoncés](../03-independent-exercises.md) pour comparer les preuves. Utilisez le micro-TP pour A, puis le laboratoire préparé pour E1 à E3.

## A · Compter avant et après filtrage

Insérez ces tâches après l’affichage des formes intermédiaires dans le micro-TP.

```yaml
- name: Compter les résultats du module et les sauts
  ansible.builtin.set_fact:
    total: "{{ p06_micro_results.results | length }}"
    executed: "{{ p06_micro_applied | length }}"

- name: Afficher les trois nombres
  ansible.builtin.debug:
    msg:
      total: "{{ total }}"
      executed: "{{ executed }}"
      skipped: "{{ (total | int) - (executed | int) }}"

- name: Comparer les comptes à la sélection attendue
  ansible.builtin.assert:
    that:
      - total | int == 3
      - executed | int == (3 if 'micro_web' in group_names else 2)
      - >-
        (total | int) ==
        (executed | int) + (p06_micro_results.results | selectattr('skipped', 'defined') | list | length)
```

`length` compte les éléments d’une liste. Les valeurs passées par `set_fact` peuvent être représentées comme chaînes numériques selon le rendu. `int` rend le calcul explicite. Comparez `total/executed/skipped`, soit `3/3/0` pour `micro-web01` et `3/2/1` pour `micro-infra01`. La dernière assertion recalcule les omissions à partir des entrées qui portent `skipped`.

## E1 · Créer et contrôler le marqueur infrastructure

Ajoutez `database: infra` à `p06_checks`. Dans une copie de travail de la solution, donnez à chaque catégorie son groupe. Conservez les pré-tâches et les paramètres de destination et d’attributs.

```yaml
when: >-
  check_item.value == 'core'
  or (check_item.value == 'web' and 'webservers' in group_names)
  or (check_item.value == 'infra' and 'infrastructure' in group_names)
```

Reprenez la tâche de retrait du marqueur web pour supprimer `database.ready` si `'infrastructure' not in group_names`. Dans le vérificateur, ajoutez `p06_infra_names: [database.ready, network.ready, os.ready]` et sélectionnez la liste attendue avec le groupe. Dans l’assertion dédiée au contenu, comparez `database.ready` à `infra`, `frontend.ready` à `web` et les deux autres à `core`. Appliquez la solution puis lancez le test complet. Sur `infra01`, `database.ready` apparaît en plus des deux marqueurs communs. Sur les hôtes web, les trois noms restent `frontend.ready`, `network.ready`, `os.ready`.

## E2 · Lire le statut par élément

Dans la solution d’origine, limitez la catégorie web avec un booléen supplémentaire.

```yaml
when: >-
  check_item.value == 'core'
  or ('webservers' in group_names and (p06_enable_frontend | default(true) | bool))
```

Avec la valeur par défaut et `--limit infra01`, affichez `p06_files.results` et retrouvez l’objet `frontend` avec `skipped: true`. Calculez `p06_files.results | rejectattr('skipped', 'defined') | list | length`, qui vaut `2`. Pour tester la désactivation sur une VM web, ajustez aussi la tâche de retrait pour supprimer le marqueur devenu hors périmètre et faites attendre au vérificateur les deux marqueurs communs. Le rejeu par défaut rétablit les trois marqueurs sur le web.

## E3 · Distinguer une absence de fichier d’une absence de réponse

Sur `web01`, vérifiez l’absence du témoin avec `stat`. Depuis le contrôleur, lancez le même contrôle d’état, puis le déploiement avec l’attente.

```bash
ansible web01 -m ansible.builtin.stat -a 'path=/var/tmp/ex294-06/not-ready'
ansible-playbook projects/06-loops-conditionals/solution/site.yml --limit web01 \
  -e p06_probe=/var/tmp/ex294-06/not-ready
```

L’appel direct indique `stat.exists: false` et réussit. Le playbook finit en `failed` après les relances parce que `until` exige `true`. Un résultat `unreachable` correspond à un échec de connexion, sans observation `stat.exists`. Il faut d’abord rétablir l’accès avant de conclure sur le fichier.
