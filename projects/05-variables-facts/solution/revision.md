# Correction et révision

## Construction S

Dans une copie du dossier du micro-TP, créez `site.yml`.

```yaml
---
- name: Diagnostiquer les valeurs résolues
  hosts: report01
  gather_facts: false
  become: false
  vars:
    option_active: false
  tasks:
    - name: Afficher les entrées
      ansible.builtin.debug:
        msg:
          type: "{{ option_active | type_debug }}"
          equipe: "{{ hostvars['reference01']['web_team'] | default('inconnue') }}"
    - name: Tester la valeur brute
      ansible.builtin.debug:
        msg: Valeur brute vraie
      when: option_active
    - name: Tester la valeur convertie
      ansible.builtin.debug:
        msg: Valeur convertie vraie
      when: option_active | bool
```

Jouez avec `ansible-playbook -i inventory.yml site.yml -e option_active=false` puis avec `-e '{"option_active":false}'`. Seule la tâche brute s’exécute dans le premier appel. Dans le second les deux sont écartées. Réduisez ensuite l’entrée d’inventaire à `reference01: {}`. L’équipe affichée vaut `inconnue`.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. La variable d’hôte gagne dans l’inventaire. Le play charge ensuite une valeur plus prioritaire.
2. Toujours `reserve`, puisque l’extra-var a priorité.
3. Une chaîne non vide est vraie en contexte booléen. `bool` la convertit en faux.
4. Pour accéder à une clé exacte comme `items` qui peut entrer en collision avec une méthode.
5. Il conserve `false`. L’argument supplémentaire `true` remplacerait aussi les valeurs fausses.

[Revenir à la fiche](../06-cheatsheet.md)
