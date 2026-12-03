# Fiche · Boucles, conditions et tentatives

| Besoin | Commande ou mot-clé |
| --- | --- |
| Parcourir un dictionnaire | `my_map \| dict2items` |
| Différencier un résultat par élément | `registered.results` |
| Lire les groupes | `group_names` |
| Borner une tentative | `until, retries, delay` |

## Aide hors ligne et pièges

`ansible-doc -t keyword when loop register until retries delay`, `ansible-doc -t filter ansible.builtin.difference` et `man stat`. `python -m pydoc jinja2.filters.sync_do_selectattr` documente le filtre Jinja. Triez avant une comparaison dont l’ordre doit être stable.

## Révision active

1. Comment Ansible combine-t-il deux entrées sous `when` ?
2. Quelle forme produit `selectattr` avant `map` ?
3. Pourquoi `register` conserve-t-il un item écarté ?
4. Quelle valeur de `stdout` arrête l’attente ?
5. Comment compter les noms distincts hors d’une liste d’exclusion ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
