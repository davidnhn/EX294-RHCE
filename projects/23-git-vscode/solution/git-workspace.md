# Correction · Dépôt bare, second clone et rejeu

Le [play de correction](git-demo-play.yml) rend `playbook_dir` côté contrôleur et copie une phrase sur l’hôte local. Dans chaque clone, le chemin absolu diffère et les octets du résultat restent identiques. Le [script complet](git-lab.sh) exécute la séance dans un dossier créé avec `mktemp -d` et le nettoie en quittant.

```bash
bash projects/23-git-vscode/solution/git-lab.sh
```

Le script crée le dépôt bare, crée `practice/runtime` dans le premier clone et écrit son `site.yml`. `git add -N` rend son contenu visible dans `git diff` sans placer le texte dans l’index. Il valide le play et le résultat, puis crée le commit avec une identité de test limitée à cette commande. La branche publiée est relue par `git ls-remote`. Un deuxième clone vérifie le SHA, exécute le même play avec Navigator natif, compare le fichier de preuve avec `git diff --no-index` et rejoue à `changed=0`. Le fichier produit est ignoré par Git.

Dans une tentative autonome, remplacez la phrase, puis modifiez le fichier de travail après `git add`. Prédisez le contenu que recevra le second clone et utilisez `git diff --cached -- site.yml` avant le commit. Réindexez la modification si elle doit faire partie du résultat publié.

Pour l’exercice R1, utilisez le [fichier Dev Container complet](../../../.devcontainer/devcontainer.json) et ouvrez le clone selon le [guide](../07-workspace.md). Le `workspaceMount` relie le clone à `/workspace`. `containerEnv` transmet la configuration à Core et Navigator et `remoteUser` fixe l’utilisateur du terminal.

Avec le CLI Dev Containers, `devcontainer up --workspace-folder "$PWD"` ouvre l’environnement et `devcontainer exec --workspace-folder "$PWD" ansible --version` mesure le runtime. Dans le terminal du conteneur, `test -w /workspace` et `test ! -S /var/run/docker.sock` valident l’accès au projet et l’isolation du moteur. Le test local a utilisé le CLI `0.80.3`. L’installation graphique des extensions se fait depuis VS Code.
