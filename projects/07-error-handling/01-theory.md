# Gestion des erreurs et reprise

Une erreur de tâche dans `block` dirige un hôte vers `rescue`. Un hôte inaccessible et une définition de tâche invalide suivent d’autres chemins. `always` s’exécute après les tâches du bloc et son éventuelle récupération. `ansible_failed_task` et `ansible_failed_result` aident à décider si la panne est récupérable.

La validation se fait sur le candidat temporaire. Le cas d’exercice récupère un rejet syntaxique attendu. Une erreur d’accès ou d’espace doit remonter. `failed_when` détermine comment interpréter un code de retour et `changed_when` décrit la modification de l’état.

[Blocs et récupération dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_blocks.html)
