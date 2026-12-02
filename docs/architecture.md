# Architecture du laboratoire

## Périmètre des VM

```mermaid
flowchart LR
  W["Windows 11 / VS Code"] -->|SSH| C["control · .10"]
  C -->|SSH| A["web01 · .11"]
  C -->|SSH| B["web02 · .12"]
  C -->|SSH| I["infra01 · .13"]
```

Le réseau `192.168.56.0/24` est privé et modifiable. Adaptez les deux inventaires, les profils réseau et les commandes de connexion du parcours en cas de collision. Un adaptateur NAT individuel sert aux mises à jour et au téléchargement des dépendances. Les travaux entre VM utilisent le réseau privé. `control` héberge le clone, la clé privée et les outils. Les trois nœuds administrés gardent le Python fourni par leurs dépôts système.

| VM | Proposition vCPU / RAM | Disque système | Disques d’exercice |
| --- | --- | --- | --- |
| control | 2 / 4 Gio | 30 Gio | — |
| web01 | 2 / 2 Gio | 20 Gio | — |
| web02 | 2 / 2 Gio | 20 Gio | — |
| infra01 | 2 / 3 Gio | 25 Gio | 2 × 8 Gio, sans partitions initiales |

L’opérateur installe les VM, configure la connectivité et pose un marqueur d’identité par console. Le compte `labadmin` reste accessible par console. L’apprenant configure `automation` au projet 03 depuis `control`. Les solutions écrivant sur les VM déclarent leurs groupes cibles et contrôlent le marqueur `/etc/ex294-lab-id` avant toute modification. Les disques sont identifiés depuis la console par chemin stable ou identifiant d’attachement vérifié. Le marqueur seul n’autorise aucune opération de stockage.

## Versions et dépendances

| Composant | Choix | Justification et preuve |
| --- | --- | --- |
| OS | RHEL 10, Python système 3.12 | AU294 et documentation RHEL 10. Vérifier `/usr/bin/python3` et les bindings sur la VM |
| Core communautaire | 2.16.15 | Fige la série AU294 pour le laboratoire et la CI. Le support communautaire de 2.16 est terminé. Préférer le runtime maintenu de Red Hat pour un usage durable |
| Navigator communautaire | 25.5.0 | Version indépendante du numéro AAP. Configurer le mode natif pour les premiers TP et vérifier le runtime réellement exécuté |
| Lint | ansible-lint 24.9.2, ansible-compat 24.9.1 | Le manifeste de lint accepte Core à partir de 2.13. Épingler aussi la bibliothèque de compatibilité maintient la génération cohérente |
| Collections | `ansible.posix` 1.6.2, `community.general` 10.7.0 | Les versions épinglées demandent Core 2.15 au minimum. Installez-les avec `ansible-galaxy collection install -r requirements.yml`. Les projets 00 à 10 utilisent Core seul |
| RHEL System Roles | Paquet `rhel-system-roles` et documentation locale | Relever la version du RPM et lister le contenu installé au projet 20. La variante communautaire `fedora.linux_system_roles` a sa propre version et son propre espace de noms |
| AAP 2.6 | Référence pour le projet 22 | Sélectionner une image 2.16 dont l’accès est disponible, vérifier Core et les collections à l’intérieur et conserver le digest. Les premiers TP s’exécutent en mode natif |

[AU294](https://www.redhat.com/fr/services/training/au294-red-hat-linux-automation-with-ansible) · [Cycle de vie de Core](https://docs.ansible.com/projects/ansible/latest/reference_appendices/release_and_maintenance.html) · [Versions d’EE prises en charge](https://access.redhat.com/support/policy/updates/ansible-automation-platform) · [Core 2.16.15](https://pypi.org/project/ansible-core/2.16.15/) · [Navigator 25.5.0](https://pypi.org/project/ansible-navigator/25.5.0/) · [Manifeste ansible-lint](https://raw.githubusercontent.com/ansible/ansible-lint/v24.9.2/.config/requirements.in) · [RHEL System Roles](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/automating_system_administration_by_using_rhel_system_roles/index)

[Exigence de version ansible.posix](https://raw.githubusercontent.com/ansible-collections/ansible.posix/1.6.2/meta/runtime.yml) · [Exigence de version community.general](https://raw.githubusercontent.com/ansible-collections/community.general/10.7.0/meta/runtime.yml)

L’image d’un EE fournit le runtime Ansible d’une exécution. Le conteneur de développement fournit l’environnement d’édition, Git et les outils de travail. Le parcours requiert les outils de développement d’Ansible et un runtime, selon les objectifs publics qui décrivent l’évaluation pratique et la reconstruction sur des systèmes fraîchement installés. L’offre de versions à l’inscription doit être vérifiée séparément. [EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux)

Rocky Linux 10 et AlmaLinux 10 offrent une variante de pratique. Vérifiez sur la variante choisie le nom et le contenu des dépôts, les bindings Python, les rôles disponibles et les paramètres de sécurité. Exécutez les validations sur RHEL 10 avant de considérer un exercice comme validé pour la cible de formation.
