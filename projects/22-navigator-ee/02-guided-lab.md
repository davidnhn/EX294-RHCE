# TP · Navigator et Execution Environments

## Identifier le runtime sans dépendre d’un moteur OCI

Avec la configuration native de la racine, prédisez le Python affiché. Lancez `ansible-navigator settings --effective -m stdout` puis `ansible-navigator run projects/22-navigator-ee/solution/site.yml -m stdout -i localhost,`. Lisez aussi `ansible-navigator doc ansible.builtin.copy -m stdout`. Quand l’image du TP est disponible, répétez les mêmes observations avec l’EE activé et relevez le chemin et l’identifiant d’image.

## Exécuter dans l’image du parcours

Depuis la racine, suivez le [cours sur les runtimes](07-runtimes.md) pour prédire les chemins, préparer les entrées, reconstruire l’image et observer les diagnostics. Le [jeu de vérification OCI](solution/check-ee.sh) applique les deux sondes locales et prépare un agent synthétique. Comparez à la sortie du venv et relevez le Core, le Python et les collections.

Sur `control` avec les VM préparées, appliquez ensuite le [scénario distant](solution/remote.md). Vérifiez la sélection et la confiance SSH avant l’écriture. Exécutez les deux modes avec la même valeur et comparez la lecture indépendante du fichier. Changez enfin la valeur depuis l’EE et prouvez la transition suivie d’un rejeu stable.
