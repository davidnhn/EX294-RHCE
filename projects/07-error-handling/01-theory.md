# Gestion des erreurs et reprise

**Prérequis** — projets 04 à 06, code retour d’une commande et résultat enregistré.

**Objectifs** — produire deux profils valides, expliquer la reprise et refuser une erreur étrangère au scénario.

- **HIGH** — échec, récupération et preuve de l’état final.
- **MEDIUM** — codes métier avec `failed_when` et changements avec `changed_when`.
- **LOW** — lecture du détail des résultats d’échec.

## Séparer le résultat de la commande de la décision Ansible

Dans `command: test -e /chemin`, le code `0` signifie présent, `1` absent et une erreur d’utilisation peut donner un autre code. Cette lecture ne change rien. `register` conserve le dictionnaire, `failed_when: probe.rc not in [0, 1]` fixe la règle d’échec et `changed_when: false` décrit l’absence d’écriture. Ansible applique ces règles sur le contrôleur après l’exécution sur la cible. Une liste sous `failed_when` exige toutes ses conditions. Pour rejeter un code inattendu **ou** une sortie incohérente, utilisez une expression avec `or`.

Dans le [micro-TP](micro-labs/playbook.yml), `block` tourne sur la cible et `copy.validate` contrôle le candidat avant de le publier. Le fichier étant mal formé, le module renvoie un dictionnaire avec `msg: failed to validate`. `rescue` identifie la tâche et cette cause avant de publier le JSON de secours. `always` relit le fichier. Une erreur de syntaxe du playbook ou une cible injoignable ne constitue pas un échec de module pris en charge par ce secours. Le récapitulatif peut afficher `rescued=1` et `failed=0`. Vérifiez le profil réellement lu en plus du récapitulatif.

Une erreur de tâche dans `block` dirige un hôte vers `rescue`. Un hôte inaccessible et une définition de tâche invalide suivent d’autres chemins. `always` s’exécute après les tâches du bloc et son éventuelle récupération. `ansible_failed_task` et `ansible_failed_result` aident à décider si la panne est récupérable.

La validation se fait sur le candidat temporaire. Le cas d’exercice récupère un rejet syntaxique attendu. Une erreur d’accès ou d’espace doit remonter. `failed_when` détermine comment interpréter un code de retour et `changed_when` décrit la modification de l’état.

[Blocs et récupération dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_blocks.html)
