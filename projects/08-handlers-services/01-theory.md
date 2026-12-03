# Handlers et services

**Prérequis** — projet 04 pour Apache et projet 07 pour la validation de candidats.

**Objectifs** — établir qu’un changement valide notifie une seule fois et qu’un rejeu stable garde le service intact.

- **HIGH** — `notify`, handlers et maintien de l’état.
- **MEDIUM** — moment de `flush_handlers` et preuve HTTP.
- **LOW** — sujets de notification partagés.

## Transformer une transition de fichier en action unique

Lorsque `copy` signale `changed: true`, `notify` met un handler en attente par hôte. Deux tâches qui signalent le même sujet déclenchent un seul handler à ce point de vidage. `listen` associe le handler à un sujet. `ansible.builtin.meta: flush_handlers` force son exécution avant une vérification qui a besoin du nouvel état. La décision et la file de notifications sont sur le contrôleur. Sur la VM, `systemd_service: state=reloaded` agit sur Apache. `state: started` maintient l’activité, tandis qu’un rechargement est une action à déclencher lors d’une transition utile.

Dans la solution, `httpd -t` valide la syntaxe du candidat. La preuve finale vient de la réponse HTTP avec `status: 200` et le champ normalisé `x_ex294_mode`. `default('')` donne une chaîne vide quand l’en-tête manque. Le test doit aussi échouer dans ce cas. Le [micro-TP](micro-labs/playbook.yml) remplace l’effet système par un fichier qui représente la configuration appliquée.

`notify` enregistre une notification quand une tâche réussie déclare un changement. Un handler peut écouter un sujet via `listen`. Plusieurs notifications du même handler dans une séquence ne causent normalement qu’une exécution. `flush_handlers` traite les notifications en attente avant une sonde qui dépend de la nouvelle configuration.

`state: started` assure l’état courant. `reloaded` demande au service de relire sa configuration. Le contrôle Apache lit le candidat temporaire avec une directive Include. Avec `force_handlers`, un handler déjà notifié peut encore tourner si une tâche ultérieure échoue sur l’hôte joignable. Décidez ce comportement en fonction des conséquences de la recharge.

[Handlers dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_handlers.html)
