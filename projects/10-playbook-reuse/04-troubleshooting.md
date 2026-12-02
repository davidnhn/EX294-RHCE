# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| La variante web est omise avec --tags web | Vérifier le tag sur l’include et dans apply | Taguer les deux niveaux |
| Une liste de tâches est traitée comme playbook | Lire la racine YAML et vérifier le niveau de l’import | Importer les plays avec import_playbook et les tâches avec import_tasks |
| Un fichier web reste présent après désactivation | Comparer l’état courant et l’absence de tâche exécutée | Déclarer state=absent quand le retrait doit faire partie du résultat |
