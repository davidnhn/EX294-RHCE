# TP · Git, VS Code et conteneur de développement

## Distinguer récupéré, indexé et publié

Dans le clone temporaire du TP, indexez le play valide. Ajoutez ensuite un commentaire au fichier, sans réindexer, et comparez `git diff` et `git diff --cached`. Prédisez le contenu que le deuxième clone verra après le push. Vérifiez avec `git show HEAD:CHEMIN` et le SHA retourné par `git ls-remote`.

## Publier depuis l’éditeur et utiliser Dev Containers

Depuis la racine du dépôt sur le contrôleur, préparez un remote bare local et un clone d’exercice ouvert dans VS Code. Travaillez avec la trame dans une branche d’exercice.

1. Sur control, créez un remote bare et clonez-le comme au projet 02. Ouvrez le clone dans VS Code via Remote SSH. Créez une branche `practice/vscode` et un playbook à partir de la trame du projet 23.
2. Sur le terminal intégré, lancez le syntax-check, relisez le diff depuis Source Control, stagez le fichier, commitez, poussez `git push -u origin practice/vscode` et contrôlez `git ls-remote origin refs/heads/practice/vscode`.
3. Installez Dev Containers et ouvrez le clone par `Dev Containers: Reopen in Container`. Assurez-vous que le moteur configuré voit l’image locale. En Podman, le paramètre de VS Code `dev.containers.dockerPath` peut pointer vers `podman`. Exécutez le playbook et son contrôle depuis le terminal du conteneur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook -i localhost, projects/23-git-vscode/solution/site.yml
ansible-playbook -i localhost, projects/23-git-vscode/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
