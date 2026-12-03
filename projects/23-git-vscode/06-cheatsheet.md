# Fiche · Git, VS Code et conteneur de développement

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les modifications indexées | `git diff --cached` |
| Publier une branche d’exercice | `git push -u origin practice/vscode` |
| Lire le runtime actif | `ansible --version` |
| Voir une référence distante | `git ls-remote origin` |

## Aide hors ligne et pièges

`git help diff`, `git help push`, `man git-rev-parse`, `ansible-doc -s ansible.builtin.debug`. Dans un éditeur distant, observez aussi `pwd` et `ansible --version` dans le terminal qui exécute réellement le play.

## Révision active

1. Que montre `git diff --cached` ?
2. Que pousse-t-on si un fichier a changé après le commit ?
3. Quelle preuve extérieure confirme la publication ?
4. Quel environnement donne le Python en Dev Containers ?
5. Comment vérifier un play sans toucher à une VM ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
