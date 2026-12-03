# Utilisateurs, groupes et privilèges

**Prérequis** — projet 03 et VM préparées, clé publique de pratique.

**Objectifs** — mesurer l’UID, les groupes, le setgid et la portée de la délégation.

- **HIGH** — identités, adhésions et permissions.
- **MEDIUM** — clé publique et délégation sudo validée.
- **LOW** — stockage d’un hash avec Vault.

## Suivre l’identité lors d’une création de fichier

`getent passwd ex294ops` donne un enregistrement NSS dont le troisième champ est l’UID. `id ex294ops` donne l’UID, le groupe principal et les groupes secondaires. Après un changement d’adhésion, une nouvelle session est nécessaire pour mesurer les groupes du processus. `user.groups` modifie les groupes supplémentaires et `append: true` préserve les inscriptions déjà présentes. `file.mode: '2770'` active setgid sur le répertoire en plus de rwx pour propriétaire et groupe. Un fichier créé dedans hérite du groupe de ce répertoire. Ses propres bits de permission dépendent encore de la création et de l’umask.

Le contrôleur lit la clé publique avec `lookup('ansible.builtin.file', chemin)`. `authorized_key` agit sur la VM. `password | default(omit)` omet l’argument quand le hash facultatif est absent. Reproduire un nouveau sel à chaque passage changerait le hash et l’état du compte. Enfin le candidat sudoers est validé par `visudo` avant installation. Un test réel de la commande autorisée mesure le résultat de la politique.

L’UID identifie le compte sur le système de fichiers. Le groupe principal et les groupes secondaires répondent à des besoins différents. `append: true` conserve les groupes existants quand on ajoute une adhésion. Le bit setgid du dossier induit l’héritage du groupe des nouveaux fichiers.

L’option `password` de `user` reçoit un hash adapté à Linux. Générez le hash une fois avec un sel aléatoire, stockez-le avec Vault et gardez `no_log` sur les tâches qui le manipulent. Une clé SSH augmente les méthodes d’accès. Une entrée sudoers peut autoriser un binaire précis.

[Gestion des utilisateurs sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_basic_system_settings/)
