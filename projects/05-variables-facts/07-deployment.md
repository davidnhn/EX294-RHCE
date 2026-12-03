# Déploiement D · Inventorier des machines de tailles différentes

**Durée conseillée** — 30 min.

## Situation et prérequis

Sur le parc préparé par le projet 03, le support doit comparer les ressources des VM à partir d’un relevé lisible par machine. Construisez le play depuis un fichier vide. Les exercices locaux du projet 05 permettent d’éprouver le calcul sans SSH.

## Entrées

Collectez le nom d’hôte, la distribution et sa version, le nombre de processeurs logiques, la mémoire en Mio et les périphériques avec leur taille. Les noms `loopN`, `ramN` et `zramN` ne figurent pas dans le relevé. Pour une observation absente, utilisez `null` pour un nombre, `inconnue` pour une chaîne et `[]` en l’absence de périphérique. Le nom d’inventaire remplace le nom d’hôte manquant.

## Résultats à démontrer

Publiez sur chaque cible `/var/tmp/ex294-hardware.json`, mode `0644`, avec le même schéma et les périphériques triés par nom. Observez deux disques, une taille manquante et une liste vide avec des données de test. Vérifiez le fichier par une collecte distincte et un rejeu sans changement à facts constants.

## Documentation hors ligne

`ansible-doc ansible.builtin.setup`, `ansible-doc -t filter ansible.builtin.dict2items ansible.builtin.to_nice_json` et `man lsblk`.

## Indices progressifs

- Dessinez la structure JSON avant d’utiliser un filtre. Chaque entrée disque porte un nom et une taille.
- Repérez le chemin de la taille dans le dictionnaire renvoyé par `setup`. Appliquez le repli au niveau du champ absent.

[Correction séparée](solution/deployment.md)
