# Git, VS Code et conteneur de développement

**Prérequis** — projets 02, 04 et 22, Git. Moteur OCI et extension uniquement pour la phase Dev Containers.

**Objectifs** — prouver la publication locale d’un commit et identifier le runtime qui valide son playbook.

- **HIGH** — clone, index, commit et push.
- **MEDIUM** — terminal VS Code et validation dans Dev Containers.
- **LOW** — comparaison entre conteneur de développement et EE.

## Suivre le fichier jusqu’à un autre clone

Le fichier que vous modifiez est dans la copie de travail. `git add` en place une version dans l’index. `git diff` montre les différences supplémentaires entre copie de travail et index. `git diff --cached` montre le contenu prévu du commit par rapport à HEAD. `git push` déplace une référence du dépôt distant vers des commits déjà créés. `git ls-remote` et un deuxième clone peuvent donc prouver ce qui a été publié, même sans interface graphique.

Le terminal VS Code peut être sur la machine locale, sur `control` via Remote SSH ou dans le Dev Container. `ansible --version` et le chemin du play affiché distinguent ces cas. Dev Containers fournit le lieu d’édition et des outils du terminal. Un EE est le runtime d’une exécution Ansible. Une image peut servir de base aux deux scénarios. Vérifiez lequel fournit le Python et les collections au moment du test.

Le clone fournit une copie de travail et une référence au remote. Le staging définit le contenu du commit. Le push publie les références vers le remote choisi. Dans l’exercice, le remote est un dépôt bare local, ce qui permet de vérifier le cycle sans accès externe.

VS Code peut gérer le terminal et l’extension Ansible côté Remote SSH. Dev Containers ouvre le répertoire de travail dans un environnement d’édition reproductible. La configuration incluse réutilise l’image préparée au projet 22 comme base et lance les outils directement dans le conteneur. Navigator peut encore utiliser un EE séparé dans d’autres séances.

[Dev Containers dans VS Code](https://code.visualstudio.com/docs/devcontainers/containers) · [Paramètres de l’extension Ansible](https://docs.ansible.com/projects/vscode-ansible/configuration/)
