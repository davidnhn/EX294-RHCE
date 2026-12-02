# Socle système persistant

Le nom statique peut différer de l’alias inventorié. `hostnamectl` observe la première valeur et Ansible utilise la seconde pour sélectionner l’hôte. Un service de temps actif peut rester non synchronisé sans source joignable. Chronyc indique la différence entre le service accessible et une synchronisation réussie.

Un paramètre appliqué avec sysctl change la valeur dans le noyau courant. La configuration persistante sous sysctl.d permet de réappliquer cette valeur au boot. Vérifiez ces deux couches et les droits des fichiers destinés à l’audit.

[Paramètres système de base de RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_basic_system_settings/)
