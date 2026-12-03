# Socle système persistant

**Prérequis** — projets 03, 05 et 08 et source de temps prévue pour la variante.

**Objectifs** — distinguer nom d’inventaire, état runtime, persistance et synchronisation réelle.

- **HIGH** — hostname, service et sysctl persistant.
- **MEDIUM** — diagnostic chrony et contrôle après reboot.
- **LOW** — validation d’une source facultative.

## Mesurer trois couches du socle

Dans le play, `inventory_hostname` vaut la chaîne `web01` puis le rendu de `p18_hostname` donne `web01.ex294.test`. `hostnamectl --static` lit le nom configuré sur la VM, tandis que le routage Ansible continue avec son alias. `systemctl is-active chronyd` montre que le démon tourne. `chronyc sources -v` et `chronyc tracking` permettent de voir si une source est effectivement sélectionnée et l’horloge synchronisée. Pour une source absente, l’expression `'present' if p18_ntp_server else 'absent'` retire uniquement le bloc géré.

`sysctl -n vm.swappiness` lit l’entier courant sous forme textuelle. Le fichier `/etc/sysctl.d/85-ex294.conf` déclare la valeur à réappliquer. `ansible.posix.sysctl` emploie `sysctl_file` pour ce fichier et `sysctl_set: true` pour le noyau. La valeur peut dériver si une configuration prioritaire intervient. Comparez le fichier, le noyau et le résultat après reboot. `stat -c '%a %u:%g' /etc/ex294-baseline` donne la preuve du mode et des propriétaires du relevé.

Le nom statique peut différer de l’alias inventorié. `hostnamectl` observe la première valeur et Ansible utilise la seconde pour sélectionner l’hôte. Un service de temps actif peut rester non synchronisé sans source joignable. Chronyc indique la différence entre le service accessible et une synchronisation réussie.

Un paramètre appliqué avec sysctl change la valeur dans le noyau courant. La configuration persistante sous sysctl.d permet de réappliquer cette valeur au boot. Vérifiez ces deux couches et les droits des fichiers destinés à l’audit.

[Paramètres système de base de RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_basic_system_settings/)
