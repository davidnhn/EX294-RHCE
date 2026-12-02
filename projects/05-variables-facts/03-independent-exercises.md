# Exercices autonomes

## E1 · Types et précédence

Comparez un booléen saisi en syntaxe clé-valeur et dans un JSON. Ajoutez une valeur de groupe `p05_tier` puis observez la valeur du play sous `--limit web02` et avec `-e p05_tier=reserve`.

## E2 · Résultat de commande

Ajoutez la version majeure à votre rapport sans décoder stdout quand le fact existe. Pour `uname`, prouvez que le rapport correspond à la sortie réelle et que le module de lecture conserve `changed=0`.

## E3 · Références entre hôtes

Affichez les noms des groupes par hôte et récupérez l’équipe du premier serveur web sous `--limit infra01`. Expliquez pourquoi l’inventaire du serveur web est disponible sans sa collecte de facts.

Recherche hors ligne. Trouvez les mots-clés `vars_files` et `register` avec `ansible-doc -t keyword`, puis les paramètres de `include_vars` et `setup`.
