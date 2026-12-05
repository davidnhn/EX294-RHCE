# Autoévaluation · Aurore

Cochez les preuves après les avoir reproduites. Gardez une trace horodatée avec le SHA ou le snapshot et masquez les secrets. Les 248 points ci-dessous correspondent aux revues du barème. Reportez séparément les contrôles d’état du correcteur et ne convertissez pas cette fiche en preuve de correction indépendante.

| Preuve | Geste et observation | Preuve minimale et réussite | Faux positif | Points |
| --- | --- | --- | --- | ---: |
| `git-clone` | Cloner le bare, relever `git remote get-url origin` et `git merge-base HEAD origin/main`. | URL ou chemin annoncé, SHA de départ et destination attendus. | Un dépôt initialisé de zéro ou un autre bare. | 12 |
| `git-branch` | Relever `git branch --show-current` et vérifier l’ancêtre de départ avec `git merge-base --is-ancestor SHA HEAD`. | Branche `atelier/aurore` issue du SHA annoncé. | Se fier au nom du répertoire. | 8 |
| `core-config` | Lire `ansible --version` et `ansible-config dump --only-changed` dans le clone sans surcharge. | Chemin actif dans le clone, inventaire et collections locaux, confiance SSH active. | Un fichier présent qui n’est pas chargé. | 18 |
| `inventory` | Lire `ansible-inventory --graph` et comparer les adresses. | Trois alias attendus dans les bons groupes avec les adresses privées de séance. | Trois alias qui pointent vers des cibles erronées. | 18 |
| `navigator-config` | Ouvrir `ansible-navigator settings --effective -m stdout` puis le graphe Navigator. | stdout, EE désactivé, politique `never` et artefact enregistré dans le clone, bon inventaire. | Déduire les réglages effectifs du YAML seul. | 16 |
| `ssh-trust` | Comparer les empreintes avec la console puis essayer par SSH avec un fichier de confiance vide distinct et le mode strict. | Trois références concordantes et une connexion refusée du fait de la confiance absente. | Confondre le refus de clé utilisateur avec le refus de clé d’hôte. | 12 |
| `ssh-key` | Créer une clé de séance, ajouter seulement sa partie publique et reprendre chaque connexion avec l’agent dédié. | Une empreinte publique et trois connexions réussies sans repli sur le bootstrap. | Agent contenant d’autres clés ou connexion réutilisée. | 18 |
| `ansible-access` | Lancer `ansible managed -m ansible.builtin.ping` puis `ansible managed -b -m ansible.builtin.command -a 'id -u'`. | Trois `pong` et trois UID `0`. | Confondre une réponse SSH avec le fonctionnement de Python ou de sudo. | 12 |
| `navigator-doc` | Ouvrir `ansible-navigator doc ansible.builtin.copy` et `ansible-navigator doc ansible.builtin.stat`, puis les exercer. | Types et sortie utile retrouvés et appliqués au marqueur, dont `stat.mode`. | Citer une option sans l’utiliser. | 16 |
| `collection-use` | Installer l’archive locale et lire `ansible-galaxy collection list`. Exécuter le play. | Version 1.0.0 attendue, chemin isolé et rôle FQCN utilisé. | Résoudre par hasard une collection globale. | 10 |
| `configuration-diagnosis` | Sur une copie, déplacer temporairement la configuration et comparer `ansible --version` et les cibles avant réparation et après. | Réglage fautif identifié et sélection corrigée observable. | Montrer uniquement l’état réparé. | 12 |
| `navigator-run` | Exécuter le point d’entrée avec Navigator natif et ouvrir l’artefact. | Même SHA, trois alias, résultats des tâches distantes et artefact de ce passage. | Montrer une exécution localhost ou un vieil artefact. | 20 |
| `vscode-nav` | Ouvrir le terminal intégré du workspace et y lire les réglages effectifs. | Observation de l’interface et chemin du clone concordant avec la sortie. | Une commande exécutée dans un terminal externe. | 8 |
| `vscode-container` | Sélectionner la réouverture dans le Dev Container et y relever `pwd` et `ansible --version`. | Indicateur graphique du conteneur, workspace attendu et Core 2.16.15. | Une commande Docker ou un terminal natif. | 8 |
| `git-index` | Lire `git diff --cached --name-status` et `git diff --cached` avant commit. | Diff indexé conservé et commit limité aux livrables autorisés, revue des secrets faite. | Revue du diff non indexé ou de simples noms. | 12 |
| `vscode-push` | Publier depuis le panneau Source Control puis relever `git ls-remote origin refs/heads/atelier/aurore`. | Geste graphique observé et SHA distant égal au commit attendu. | Une publication uniquement CLI ou un SHA d’une branche différente. | 18 |
| `second-clone` | Cloner la branche ailleurs, installer la collection et rejouer le point d’entrée. | Autre racine, même SHA, ressources résolues dans ce clone et trois hôtes traités. | Réutiliser la configuration ou les collections du premier clone. | 15 |
| `convergence` | Rejouer sans sélection partielle après le premier passage complet. | Trois récapitulatifs avec `changed=0`, sans échec, et sondes réussies. | Un rejeu qui saute les tâches ou un hôte. | 5 |
| `reconstruction` | Restaurer la base autorisée et reprendre depuis le bare et les ressources de séance. | Snapshot de départ et SHA relevés, vérification intégrale réussie après reconstruction. | Rejouer sur les machines déjà configurées. | 10 |

Les vérifications [Git et Ansible](check-controller.sh) se lancent depuis le clone, avec le chemin du bare et le SHA initial attestés. Elles couvrent l’ascendance, la branche, le SHA publié, le fichier actif, le paramètre SSH et les groupes. L’observation de VS Code et les états distants restent à apporter.

```bash
bash /chemin/de/confiance/exam-06/check-controller.sh "$bare" "$sha_initial"
```
