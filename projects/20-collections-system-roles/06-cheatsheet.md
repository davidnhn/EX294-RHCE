# Fiche · Galaxy, collections et rôles système RHEL

| Besoin | Commande ou mot-clé |
| --- | --- |
| Construire un tarball local | `ansible-galaxy collection build CHEMIN` |
| Installer depuis un artefact | `ansible-galaxy collection install ./namespace-name-version.tar.gz` |
| Lire le contenu disponible | `ansible-galaxy collection list ; ansible-doc -t role` |
| Trouver la doc du RPM | `rpm -ql rhel-system-roles` |
