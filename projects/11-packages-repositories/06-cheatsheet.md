# Fiche · Paquets, dépôts et signatures

| Besoin | Commande ou mot-clé |
| --- | --- |
| Interroger les RPM | `rpm -q` |
| Vérifier la signature | `rpmkeys --checksig --verbose` |
| Gérer une clé | `ansible.builtin.rpm_key` |
| Configurer et employer un dépôt | `ansible.builtin.yum_repository ; ansible.builtin.dnf` |
