# Exercices autonomes

## S · Écrire un inventaire statique pour deux alias locaux

Créez un fichier YAML vide avec deux alias locaux `alpha` et `beta` sous `lab`. Donnez à `lab` la variable de groupe `team=ops` et à `beta` la valeur `team=app`. Prouvez que l’exclusion de `beta` donne uniquement `alpha` et que `beta` rend `app`. Vérifiez enfin le `pong` des deux alias sans SSH.

1. Distinguez l’inventaire des groupes et les options de connexion.
2. Contrôlez d’abord le graphe puis les variables résolues avant l’exécution.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Deux inventaires et une exception

Dans un dossier de travail, reconstruisez les groupes en INI puis YAML. Faites varier le port d’un seul alias et définissez `web_team` pour tous les web, avec une exception pour `web02`. Faites afficher `infra01` uniquement, puis `web01` uniquement, avec deux expressions. Vérifiez le port avec `ansible-inventory --host`.

## E2 · Configuration explicite

Dans un autre répertoire, créez un fichier `ansible.cfg` d’exercice avec un inventaire de chemin absolu et `forks = 2`. Prouvez le fichier lu depuis deux emplacements et l’origine de la valeur. Rétablissez le fichier du parcours.

## E3 · Navigator et module inconnu

Depuis VS Code, configurez le mode stdout et le runtime natif. Faites afficher le graphe avec Navigator. En utilisant uniquement la documentation locale, retrouvez les paramètres de `copy` pour un fichier de texte créé à partir d’une chaîne. Retrouvez aussi la structure du module `debug` et exécutez le [playbook corrigé](solution/playbook.yml) sur l’inventaire inline `localhost,`.
