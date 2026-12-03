# Firewalld et SELinux

**Prérequis** — projets 08 et 13, VM web RHEL avec SELinux enforcing et accès console.

**Objectifs** — attribuer une panne à l’écoute, à la zone réseau ou à l’étiquette SELinux par des preuves distinctes.

- **HIGH** — règle runtime/permanente et SELinux enforcing.
- **MEDIUM** — contexte de chemin, type de port et validation HTTP.
- **LOW** — lecture ciblée des journaux AVC.

## Tester les trois portes d’accès

Sur la cible, `ss -ltn` vérifie l’écoute. `firewall-cmd --zone=internal --query-port=18094/tcp` observe la règle runtime. Le même appel avec `--permanent` observe celle conservée au redémarrage. `getenforce` doit retourner `Enforcing`. Avec `ls -Z` et `matchpathcon -V`, comparez contexte actuel et contexte attendu. Une page accessible depuis `127.0.0.1` reste compatible avec un filtrage entrant. Testez depuis `control` pour observer le chemin du réseau privé.

`community.general.sefcontext` fixe la règle persistante, puis `restorecon` applique le contexte aux fichiers existants. La solution interprète la sortie verbeuse de la commande avec `stdout ~ stderr` (texte concaténé), `trim` (texte sans blanc de bord), puis `length > 0` (booléen) pour déclarer une relabellisation. `seport` modifie le type SELinux du port. `ansible.posix.firewalld` exprime l’ouverture avec `permanent: true` et `immediate: true`. Les requêtes sur la cible et depuis le contrôleur vérifient les effets.

Firewalld filtre le trafic entrant par zone. SELinux contrôle ce que httpd peut faire sur la machine. Un contexte de fichier persistant se déclare par une règle, puis s’applique avec restorecon. Les labels de port déterminent les ports qu’un domaine peut utiliser. Les booléens ajustent la politique du service. L’exercice maintient enforcing et laisse le booléen d’accès réseau sortant désactivé.

`semanage` indique la politique configurée. `matchpathcon -V` compare le contexte effectif au contexte attendu. Une règle de zone peut exister seulement en mémoire ou être permanente. Une lecture HTTP depuis control démontre le trajet réellement emprunté.

[SELinux sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/using_selinux/) · [Pare-feu sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/configuring_firewalls_and_packet_filters/)
