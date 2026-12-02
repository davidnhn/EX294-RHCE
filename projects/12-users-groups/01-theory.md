# Utilisateurs, groupes et privilèges

L’UID identifie le compte sur le système de fichiers. Le groupe principal et les groupes secondaires répondent à des besoins différents. `append: true` conserve les groupes existants quand on ajoute une adhésion. Le bit setgid du dossier induit l’héritage du groupe des nouveaux fichiers.

L’option `password` de `user` reçoit un hash adapté à Linux. Générez le hash une fois avec un sel aléatoire, stockez-le avec Vault et gardez `no_log` sur les tâches qui le manipulent. Une clé SSH augmente les méthodes d’accès. Une entrée sudoers peut autoriser un binaire précis.

[Gestion des utilisateurs sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_basic_system_settings/)
