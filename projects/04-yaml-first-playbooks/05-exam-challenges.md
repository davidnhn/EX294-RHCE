# Défi · Reconstruire un service web en 30 minutes

Depuis `03-ready`, créez un playbook capable de remettre les deux hôtes web dans l’état du TP. Écrivez-le avec la documentation locale. Appliquez-le avec `ansible-playbook` et Navigator. Exécutez le contrôle fonctionnel depuis un terminal distinct.

Validez les trois séquences suivantes.

1. Deux exécutions consécutives et un contrôle HTTP. Le second récapitulatif doit afficher `changed=0` pour chaque hôte ciblé. Utilisez `bash projects/04-yaml-first-playbooks/tests/check-idempotence.sh CHEMIN_DU_PLAYBOOK`.
2. Redémarrage en série et nouveau contrôle. Vérifiez la disponibilité de la console et les cibles avant de confirmer l’opération.

   ```bash
   ansible-playbook projects/00-lab-environment/tests/reboot-managed.yml \
     --limit webservers -e lab_reboot_confirm=true
   ansible-playbook projects/04-yaml-first-playbooks/tests/verify.yml
   ```

3. Restauration des deux VM web à `03-ready`. Vérifiez que le contrôle échoue d’abord à cause de l’état initial, puis rejouez le playbook sans action manuelle sur les cibles. Le contrôle doit réussir sur les deux VM.
