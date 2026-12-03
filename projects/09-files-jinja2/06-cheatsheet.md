# Fiche · Fichiers et templates Jinja2

| Besoin | Commande ou mot-clé |
| --- | --- |
| Fichier complet et dynamique | `ansible.builtin.template` |
| État d’un chemin | `ansible.builtin.stat` |
| Énumérer et collecter | `ansible.builtin.find ; ansible.builtin.fetch` |
| Lister, trier et fournir un repli | `groups, sort, default` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.file ansible.builtin.copy ansible.builtin.template` puis `ansible-doc -s ansible.builtin.find ansible.builtin.slurp ansible.builtin.fetch ansible.builtin.lineinfile ansible.builtin.blockinfile`. `man find` et `man cmp` servent aux preuves. Le sens de `fetch` est cible vers contrôleur.

## Révision active

1. Qui produit le contenu du template ?
2. Que renvoie `find` sous `files` ?
3. Quand préférer `slurp` à `fetch` ?
4. Pourquoi garder `{mark}` dans un marqueur ?
5. Quelle ligne doit rester intacte dans le fichier hérité ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
