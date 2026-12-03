# Exercices autonomes

## S · Construire et publier une preuve vers un dépôt bare local

Depuis un playbook vide, écrivez un play local qui affiche `formation Git`. Validez syntaxe et exécution, puis commitez-le et poussez vers un dépôt bare temporaire. Prouvez que le SHA local correspond à la branche du remote et que le fichier du deuxième clone donne la même sortie.

1. Séparez fichiers modifiés, fichiers indexés et commit.
2. Vérifiez la branche distante et exécutez le fichier depuis un deuxième clone.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Configurer Navigator depuis l’éditeur

Dans le terminal intégré natif, activez le venv. Modifiez le projet d’exercice pour afficher Navigator en mode stdout et utilisez `ansible-navigator settings --effective`. Depuis le conteneur, exécutez `ansible-playbook` directement.

## E2 · Développement conteneurisé

Ouvrez le projet dans le dev container. Relevez les chemins de git et ansible, lancez un playbook local puis comparez le runtime à celui du poste.

## E3 · Conflit de staging

Faites deux changements dans un document, n’en stagez qu’un depuis Source Control. Montrez le diff indexé et contrôlez le SHA poussé avec un deuxième clone.

Recherche hors ligne. Trouvez les options avec `git help clone`, `git help add`, `git help push` et `ansible-playbook --help` depuis le terminal intégré.
