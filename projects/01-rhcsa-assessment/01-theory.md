# Mesurer ses acquis Linux

Un service peut être actif en mémoire et désactivé au démarrage. Un montage peut fonctionner jusqu’à la prochaine lecture de `fstab`. Une règle firewalld peut être absente de la configuration permanente. Après chaque manipulation, observez l’état en cours, la configuration persistante et l’état réellement obtenu après reboot si l’objectif l’exige.

Pour chaque station, attribuez-vous 0, 1 ou 2 points par action. Zéro si l’état final échoue, un avec l’aide du corrigé et deux si vous avez reproduit la tâche avec la documentation locale. Gardez une trace par identifiant EX200. La réussite du script de contrôle confirme des résultats sélectionnés. Les transitions comme monter puis démonter se démontrent avec deux preuves horodatées.

Les commandes à privilèges s’exécutent depuis la console des VM de laboratoire. Lisez `/etc/ex294-lab-id` et comparez la liste des disques à celle du projet 00 avant tout changement. Pour une station qui touche le boot ou le réseau, prévoyez un moyen de revenir à la console. [Objectifs EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)
