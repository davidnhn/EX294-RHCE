# Mesurer ses acquis Linux

**Prérequis** — projet 00 et commandes shell de base. Le script de lecture se teste aussi sous WSL.

**Objectifs** — produire une preuve runtime et persistante et écrire un filtre qui distingue `active` de `inactive`.

- **HIGH** — observations Linux et interprétation des codes.
- **MEDIUM** — comparaison avant/après et rejeu.
- **LOW** — variations de fin de ligne du fichier d’entrée.

## Interpréter le résultat d’une commande

Un retour de commande fournit des données sur stdout et un code d’exécution. Avec `printf '%s\n' 'sshd active' 'httpd inactive' | grep -x 'sshd active'`, stdout contient une ligne et le code vaut 0. En cherchant une ligne absente, stdout est vide et grep retourne 1. Une erreur de lecture peut donner 2. Capturez `$?` immédiatement. En Ansible, `register` expose séparément `stdout` et `rc`. À l’inverse, un statut `ok` dans une tâche de lecture ne prouve pas qu’un service est activé au démarrage.

Dans un script qui lit deux colonnes, l’égalité exacte de la deuxième colonne permet de compter les services actifs. Une recherche de sous-chaîne sur `active` inclut aussi `inactive`. Produisez un cas positif, un cas sans correspondance et un fichier inaccessible.

Un service peut être actif en mémoire et désactivé au démarrage. Un montage peut fonctionner jusqu’à la prochaine lecture de `fstab`. Une règle firewalld peut être absente de la configuration permanente. Après chaque manipulation, observez l’état en cours, la configuration persistante et l’état réellement obtenu après reboot si l’objectif l’exige.

Pour chaque station, attribuez-vous 0, 1 ou 2 points par action. Zéro si l’état final échoue, un avec l’aide du corrigé et deux si vous avez reproduit la tâche avec la documentation locale. Gardez une trace par identifiant EX200. La réussite du script de contrôle confirme des résultats sélectionnés. Les transitions comme monter puis démonter se démontrent avec deux preuves horodatées.

Les commandes à privilèges s’exécutent depuis la console des VM de laboratoire. Lisez `/etc/ex294-lab-id` et comparez la liste des disques à celle du projet 00 avant tout changement. Pour une station qui touche le boot ou le réseau, prévoyez un moyen de revenir à la console. [Objectifs EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)
