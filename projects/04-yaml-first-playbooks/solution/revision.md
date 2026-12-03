# Correction et révision

## Construction S

Enregistrez ce play dans le répertoire temporaire choisi.

```yaml
---
- name: Construire une fiche
  hosts: localhost
  connection: local
  gather_facts: false
  become: false
  tasks:
    - name: Livrer les deux lignes
      ansible.builtin.copy:
        dest: "{{ playbook_dir }}/fiche.txt"
        mode: '0644'
        content: |
          Formation
          prêt
```

Exécutez deux fois `ansible-playbook -i localhost, site.yml`. Vérifiez avec `printf 'Formation\nprêt\n' | cmp - fiche.txt` et `stat -c '%a' fiche.txt`. `playbook_dir` se résout côté contrôleur et la destination locale désigne la même machine.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. La racine est une liste de plays et les arguments du module forment un dictionnaire.
2. Le premier conserve les sauts. Le second forme `alpha beta` sans saut final.
3. Une valeur nulle satisfait `is none`. Une clé absente échoue à `is defined`.
4. Le titre est rendu sur le contrôleur. Le fichier est comparé sur la cible.
5. Une lecture des propriétés du fichier et la preuve que les tâches et la cible prévues ont été évaluées.

[Revenir à la fiche](../06-cheatsheet.md)
