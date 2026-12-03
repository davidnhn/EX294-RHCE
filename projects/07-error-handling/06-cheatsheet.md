# Fiche · Gestion des erreurs et reprise

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les champs du retour | `rc, stdout, stderr, failed` |
| Grouper et récupérer | `block, rescue, always` |
| Définir un échec | `failed_when` |
| Contrôler un fichier | `python3 -m json.tool` |

## Aide hors ligne et pièges

`ansible-doc -t keyword block rescue always failed_when changed_when`, `ansible-doc ansible.builtin.copy` et `man test`. Le code de lecture admis et la réussite du scénario sont des contrôles distincts.

## Révision active

1. Quand un code 1 de `test -e` peut-il être admis ?
2. Que change `changed_when: false` ?
3. Quand `rescue` tourne-t-il ?
4. Pourquoi inspecter `ansible_failed_result.msg` ?
5. Que prouve un `rescued=1` ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
