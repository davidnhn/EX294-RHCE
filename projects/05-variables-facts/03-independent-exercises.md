# Exercices autonomes

Travaillez en local pour A et utilisez le laboratoire `03-ready` pour E1 à E3. Conservez les sorties utiles avant de consulter les [corrections séparées](solution/exercices.md).

## A · Produire un rapport avec une donnée facultative

Dans une copie de travail du micro-TP, traitez `web_team` comme facultatif. Le rapport doit donner `plateforme` avec l’inventaire fourni, puis `non renseignée` si vous retirez seulement cette clé de `reference01`. Prouvez les deux résultats avec `--limit report01` et la valeur effective d’inventaire. Gardez les vérifications du noyau et de relecture JSON.

1. Affichez l’inventaire de `reference01` dans les deux cas. Quel accès échoue lorsque seule la clé disparaît ?
2. Placez la valeur de repli sur la clé facultative et adaptez la preuve finale pour comparer les deux exécutions à des résultats attendus explicites.

## E1 · Types et précédence

Comparez un booléen saisi en syntaxe clé-valeur et dans un JSON. Ajoutez une valeur de groupe `p05_tier` puis observez la valeur du play sous `--limit web02` et avec `-e p05_tier=reserve`.

1. Vérifiez la valeur d’inventaire avec `ansible-inventory` et les types avec `type_debug` dans le play.
2. Lisez aussi `tier` dans le JSON produit sur `web02` pour vérifier que la priorité observée a bien influencé le fichier.

## E2 · Résultat de commande

Ajoutez la version majeure à votre rapport sans décoder stdout quand le fact existe. Pour `uname`, prouvez que le rapport correspond à la sortie réelle et que le module de lecture conserve `changed=0`.

1. Cherchez la clé avec `setup` et le type de sa valeur dans `ansible_facts`.
2. Utilisez le test séparé pour comparer le rapport décodé à une nouvelle observation de la VM, puis comparez `uname -r` dans sa console.

## E3 · Références entre hôtes

Affichez les noms des groupes par hôte et récupérez l’équipe du premier serveur web sous `--limit infra01`. Expliquez pourquoi l’inventaire du serveur web est disponible sans sa collecte de facts.

1. Affichez `group_names` pour l’hôte courant et `groups['webservers']` pour le groupe entier.
2. Sélectionnez l’alias dans la liste et comparez l’équipe lue via `hostvars` à `ansible-inventory --host`. Vérifiez les cibles jouées dans le récapitulatif.
