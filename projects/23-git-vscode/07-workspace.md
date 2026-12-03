# Choisir le terminal, préparer le conteneur et publier un play

**Prérequis** — Git, le venv du parcours et le projet 22. **Durée conseillée** — 35 min pour le cycle Git, puis 30 min pour la phase Dev Containers hors construction. Le dépôt bare de pratique se trouve dans un dossier temporaire.

## Identifier le lieu d’exécution

```mermaid
flowchart LR
    U["VS Code"] --> W["Workspace Linux ou WSL"]
    W -->|"Montage lecture et écriture /workspace"| D["Dev Container, éditeur et terminal"]
    W --> O["Moteur OCI sur l’hôte du workspace"]
    O --> D
    O --> E["EE séparé lancé depuis le terminal hôte"]
    D -->|"Core ou Navigator natif"| R["Exécution locale dans le Dev Container"]
    E -->|"SSH explicite"| V["VM de laboratoire"]
```

Un Dev Container facilite l’édition, la validation et la répétition des outils dans une session de développement. Un EE fournit le runtime d’une exécution Ansible. Ici, les deux peuvent partir de la même image de formation. Le Dev Container n’a besoin d’aucun moteur interne dans le scénario de base. Depuis le terminal WSL ou Linux à côté de VS Code, vous pouvez lancer un EE séparé pour le TP distant. Cette organisation évite de transmettre au Dev Container le socket du moteur, dont la possession permet de contrôler le moteur et d’accéder aux fichiers qu’il peut monter.

| Fichier ou paramètre | Effet à prouver |
| --- | --- |
| [devcontainer.json](../../.devcontainer/devcontainer.json) et `image` | Charge le tag local construit au projet 22. Vérifiez le moteur et l’ID d’image sur le poste qui exécute Dev Containers. |
| `remoteUser: ex294` | Le terminal et les extensions travaillent sous un utilisateur non-root. `id` donne l’identité effective. |
| `updateRemoteUserUID: false` | Conserve l’UID 1000 de l’image construite. Sur un hôte Linux dont l’UID diffère, vérifiez l’écriture dans le clone ou utilisez une configuration locale avec mise à jour de l’UID. |
| `workspaceMount` et `workspaceFolder` | Le clone de l’apprenant est monté sous `/workspace`. L’édition et Git portent sur une même copie de travail. |
| `containerEnv` | `ANSIBLE_CONFIG` sélectionne `/workspace/ansible.cfg`. `ANSIBLE_NAVIGATOR_CONFIG` pointe vers le réglage natif du dépôt. `ANSIBLE_HOST_KEY_CHECKING` maintient la confiance SSH. |
| Extensions et chemins `/opt/ex294/bin` | L’extension Ansible et le terminal utilisent l’image du parcours. Les exécutables `ansible`, `ansible-lint`, Python et Navigator sont fournis par la recette du projet 22. |

### Windows 11 avec WSL 2

1. Installez ou activez un moteur OCI Linux accessible depuis la distribution du workspace. Avec Docker Desktop, activez son intégration pour cette distribution. Depuis WSL, vérifiez la section **Server** de `docker version` et utilisez un clone Linux privé dans cette distribution.
2. Ouvrez le clone depuis WSL avec `code .` et installez l’extension Dev Containers dans VS Code. Préparez l’image avec `EX294_OCI_ENGINE=docker` et la [recette du projet 22](../22-navigator-ee/07-runtimes.md). Exécutez `docker image inspect localhost/ex294-ee:2.16.15` depuis le même terminal WSL.
3. Lancez `Dev Containers: Reopen in Container`. Dans le nouveau terminal intégré, mesurez les outils ci-dessous avant de lancer un play.

### Linux

Ouvrez le clone sur le poste qui possède le moteur, ou sur le poste distant choisi via VS Code Remote SSH. Avec Docker, utilisez le contexte qui contient l’image. Pour Podman, le parcours de construction utilise `EX294_OCI_ENGINE=podman`. Vérifiez aussi que votre installation de Dev Containers peut employer ce moteur et voit la même image. Gardez le démarrage de l’EE dans un terminal du poste hôte.

```bash
pwd
id
git --version
python --version
ansible --version
ansible-lint --version
ansible-navigator --version
ansible-navigator settings --effective -m stdout --ee false
ansible-navigator run projects/22-navigator-ee/solution/site.yml -i localhost, -m stdout --ee false
```

Attendez `/workspace`, l’utilisateur `ex294`, Core `2.16.15`, Navigator `25.5.0` et ansible-lint `24.9.2`. Essayez la validation YAML de l’éditeur sur une copie d’exercice. Si un terminal utilise un autre Python, vérifiez d’abord son contexte et le chemin affiché par Core. [Docker Desktop avec WSL](https://docs.docker.com/desktop/features/wsl/) · [Dev Containers dans VS Code](https://code.visualstudio.com/docs/devcontainers/containers) · [Paramètres de l’extension Ansible](https://docs.ansible.com/projects/vscode-ansible/configuration/)

## Construire et publier hors ligne

Créez un `site.yml` vide dans un clone d’un dépôt bare temporaire, depuis un terminal VS Code ou Linux. Écrivez un play local qui crée `resultat.txt` en mode `0644` avec une phrase d’exercice. Après validation, indexez le YAML, commitez, poussez sur une branche de pratique et créez un second clone de cette branche. Dans le deuxième clone, refaites l’exécution avec Navigator natif et démontrez le même contenu ainsi que zéro changement au rejeu.

**Entrées** — une phrase en UTF-8, le chemin du clone, une branche `practice/runtime`. **Preuves** — contrôle de syntaxe, diff relu, SHA retrouvé côté bare et dans le second clone, fichier comparé avec `git diff --no-index`. **Aide locale** — `git help diff`, `git help push`, `ansible-doc -s ansible.builtin.copy` et `ansible-navigator run --help`.

### Indices progressifs

1. Pour distinguer la copie de travail de l’index, observez les diffs avant et après ajout du contenu.
2. Donnez au résultat un chemin calculé à partir du play courant. La partie commune du contrôle doit fonctionner dans les deux clones.
3. Comparez `git rev-parse HEAD`, `git ls-remote` et les octets générés. Un push réussi ne prouve pas l’exécution du play.

[Correction exécutable séparée](solution/git-workspace.md)
