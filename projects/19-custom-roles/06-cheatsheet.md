# Fiche · Rôles réutilisables

| Besoin | Commande ou mot-clé |
| --- | --- |
| Initialiser un rôle | `ansible-galaxy role init NOM` |
| Valeurs modifiables | `defaults/main.yml` |
| Métadonnées et dépendances | `meta/main.yml` |
| Importer un rôle | `ansible.builtin.import_role` |

## Aide hors ligne et pièges

`ansible-galaxy role init --help`, `ansible-doc ansible.builtin.import_role ansible.builtin.include_role`, `ansible-doc -s ansible.builtin.template` et `man stat`. Placez les réglages surchargés par les appelants dans les defaults.

## Révision active

1. Quand une valeur dans defaults cède-t-elle ?
2. Où déclarer la préparation par un rôle commun ?
3. Quand les tâches importées deviennent-elles visibles ?
4. Pourquoi sérialiser le profil avec `to_json` ?
5. Que change campus sur infra01 et web01 dans le TP de rôle ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
