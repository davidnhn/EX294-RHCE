# Correction et révision

## Construction S

Dans le répertoire d’exercice, créez `site.yml`.

```yaml
---
- name: Exécuter un rôle de collection
  hosts: localhost
  connection: local
  gather_facts: false
  become: false
  tasks:
    - name: Publier une notice d'exercice
      ansible.builtin.include_role:
        name: labops.training.notice
      vars:
        notice_path: "{{ playbook_dir }}/notice.txt"
        notice_message: Collection testée
```

Installez `labops-training-1.0.0.tar.gz` avec `ansible-galaxy collection install -p "$work/runtime" CHEMIN_DU_TARBALL`. Jouez deux fois avec `ANSIBLE_COLLECTIONS_PATH="$work/runtime" ansible-playbook -i localhost, "$work/site.yml"`. Lisez la version avec `collection list -p "$work/runtime"` et le fichier avec `cat "$work/notice.txt"`.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le rôle assemble des tâches et ressources. Le module réalise une action ou lecture élémentaire.
2. Le rôle notice de la collection labops.training dans ce play.
3. La présence du contenu et sa version sur un chemin de recherche.
4. Pour tester la version et l’appel sans modifier le contenu habituel du runtime.
5. Observer les sources et la synchronisation sur la cible, en complément du résultat déclaré du play.

[Revenir à la fiche](../06-cheatsheet.md)
