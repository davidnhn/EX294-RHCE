# Fiche · Utilisateurs, groupes et privilèges

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les identifiants | `getent passwd ; id` |
| Conserver les groupes | `append: true` |
| Valider les droits | `visudo -cf chemin` |
| Tester une identité | `runuser -u nom -- commande` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.user ansible.builtin.group ansible.posix.authorized_key`, `man id`, `man getent`, `man chmod` et `man visudo`. Ne confondez pas héritage de groupe et héritage de tous les bits de mode.

## Révision active

1. Comment distinguer groupe principal et secondaire ?
2. Que protège `append: true` ?
3. Que donne setgid à un nouveau fichier ?
4. D’où vient la clé lue par lookup ?
5. Pourquoi utiliser `default(omit)` ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
