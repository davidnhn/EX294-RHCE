# Firewalld et SELinux

Firewalld filtre le trafic entrant par zone. SELinux contrôle ce que httpd peut faire sur la machine. Un contexte de fichier persistant se déclare par une règle, puis s’applique avec restorecon. Les labels de port déterminent les ports qu’un domaine peut utiliser. Les booléens ajustent la politique du service. L’exercice maintient enforcing et laisse le booléen d’accès réseau sortant désactivé.

`semanage` indique la politique configurée. `matchpathcon -V` compare le contexte effectif au contexte attendu. Une règle de zone peut exister seulement en mémoire ou être permanente. Une lecture HTTP depuis control démontre le trajet réellement emprunté.

[SELinux sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/using_selinux/) · [Pare-feu sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_firewalls_and_packet_filters/)
