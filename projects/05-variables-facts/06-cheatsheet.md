# Fiche · Variables, facts et résultats

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les variables d’un hôte | `ansible-inventory --host web02` |
| Voir les facts réseau | `ansible web01 -m ansible.builtin.setup -a 'filter=ansible_default_ipv4'` |
| Contrôler un résultat | `result.rc == 0` |
| Introspecter les données | `type_debug, dict2items, join` |

## Aide hors ligne et pièges

`ansible-inventory --help`, `ansible-doc -t keyword vars_files register`, `ansible-doc -t filter ansible.builtin.bool ansible.builtin.default` et `man uname`. Vérifiez le type après un passage par `-e`.

## Révision active

1. Pourquoi l’inventaire affiche-t-il `hote` et le play `fichier` ?
2. Que résout l’extra-var `p05_scope_value=reserve` après `set_fact` ?
3. Pourquoi une chaîne `false` déclenche-t-elle une tâche ?
4. Quand les crochets sont-ils nécessaires ?
5. Que conserve `default('x')` sur `false` ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
