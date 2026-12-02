# Paquets, dépôts et signatures

Le paquet RPM possède un nom, une version et un release. Le dépôt fournit des métadonnées et indique les paquets disponibles. `gpgcheck` valide les signatures des paquets. `repo_gpgcheck` répond à une autre question, celle de la signature des métadonnées. Le dépôt d’exercice conserve les signatures de paquets de la distribution. Pour une gestion de versions, `present` est plus déterministe que `latest`, dont l’effet dépend des versions disponibles.

La clé placée dans le dépôt local est publique. Relevez son empreinte dans une source approuvée et comparez-la à la clé exportée avant installation.

[Gestion des logiciels avec DNF sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/)
