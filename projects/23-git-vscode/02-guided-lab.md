# TP · Git, VS Code et conteneur de développement

## Distinguer récupéré, indexé et publié

Dans le clone temporaire du TP, indexez le play valide. Ajoutez ensuite un commentaire au fichier, sans réindexer, et comparez `git diff` et `git diff --cached`. Prédisez le contenu que le deuxième clone verra après le push. Vérifiez avec `git show HEAD:CHEMIN` et le SHA retourné par `git ls-remote`.

## Publier depuis l’éditeur et utiliser Dev Containers

Depuis la racine du dépôt sur le contrôleur, suivez le [guide du workspace](07-workspace.md) pour choisir le moteur et le terminal. Préparez un remote bare local et un clone d’exercice ouvert dans VS Code. Écrivez le play dans un fichier vide sur votre branche d’exercice.

1. Sur control, créez un remote bare et clonez-le comme au projet 02. Ouvrez le clone dans VS Code via Remote SSH. Créez une branche `practice/vscode` et le playbook décrit dans l’exercice.
2. Sur le terminal intégré, lancez le syntax-check, relisez le diff depuis Source Control, stagez le fichier, commitez, poussez `git push -u origin practice/vscode` et contrôlez `git ls-remote origin refs/heads/practice/vscode`.
3. Installez Dev Containers et ouvrez le clone par `Dev Containers: Reopen in Container`. Assurez-vous que le moteur configuré voit l’image locale. En Podman, le paramètre de VS Code `dev.containers.dockerPath` peut pointer vers `podman`. Exécutez le playbook et son contrôle depuis le terminal du conteneur.

Comparez la publication au [corrigé exécutable avec second clone](solution/git-workspace.md). Pour la sonde du conteneur, appliquez la [solution](solution/site.yml) puis lancez le contrôle séparé.

```bash
ansible-playbook -i localhost, projects/23-git-vscode/solution/site.yml
ansible-playbook -i localhost, projects/23-git-vscode/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
