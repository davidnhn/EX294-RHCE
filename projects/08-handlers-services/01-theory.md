# Handlers et services

`notify` enregistre une notification quand une tâche réussie déclare un changement. Un handler peut écouter un sujet via `listen`. Plusieurs notifications du même handler dans une séquence ne causent normalement qu’une exécution. `flush_handlers` traite les notifications en attente avant une sonde qui dépend de la nouvelle configuration.

`state: started` assure l’état courant. `reloaded` demande au service de relire sa configuration. Le contrôle Apache lit le candidat temporaire avec une directive Include. Avec `force_handlers`, un handler déjà notifié peut encore tourner si une tâche ultérieure échoue sur l’hôte joignable. Décidez ce comportement en fonction des conséquences de la recharge.

[Handlers dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_handlers.html)
