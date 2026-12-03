# Correction et révision

## Construction S

Utilisez `ansible-playbook -i chemin/vers/inventory.yml site.yml` avec l’[inventaire local](../micro-labs/inventory.yml).

```yaml
---
- name: Sélectionner des contrôles par alias
  hosts: micro_lab
  gather_facts: false
  become: false
  vars:
    checks:
      - {name: os, target: all}
      - {name: frontend, target: micro_web}
      - {name: database, target: micro_infra}
  tasks:
    - name: Afficher chaque nom retenu
      ansible.builtin.debug:
        msg: "{{ check.name }}"
      loop: "{{ checks }}"
      loop_control:
        loop_var: check
      when: check.target == 'all' or check.target in group_names
      register: seen

    - name: Vérifier la sélection par alias
      ansible.builtin.assert:
        that:
          - seen.results | length == 3
          - seen.results | selectattr('skipped', 'defined') | list | length == 1
          - >-
            (seen.results | rejectattr('skipped', 'defined') | map(attribute='check.name') | list)
            == (['os', 'frontend'] if 'micro_web' in group_names else ['os', 'database'])
```

`seen.results` contient aussi l’objet écarté. `rejectattr` garde les deux dictionnaires exécutés. `map` lit `check.name` dans chacun et `list` matérialise les noms. Le récapitulatif reste à `changed=0`.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Par un ET logique. Utilisez `or` dans une expression pour autoriser l’une des branches.
2. Une séquence d’objets complets filtrés. `map` peut ensuite projeter un attribut.
3. Le résultat global couvre les itérations évaluées. L’entrée écartée porte son statut.
4. La chaîne `'3'`, convertie en entier avant la comparaison.
5. Calculez la différence des noms et des exclusions, puis sa longueur.

[Revenir à la fiche](../06-cheatsheet.md)
