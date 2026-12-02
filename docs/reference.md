# Repères de révision

## Glossaire

| Terme | Sens |
| --- | --- |
| Contrôleur | Machine ou environnement qui lance Ansible et résout les fichiers locaux |
| Nœud géré | Système ciblé par la connexion, les modules et l’élévation |
| Inventaire | Hôtes et groupes nommés, reliés à des adresses et des variables |
| Fact | Donnée observée sur un hôte, par exemple `ansible_facts.os_family` |
| Play | Association d’une cible à une suite de tâches et options d’exécution |
| Tâche et module | Appel d’une unité d’action avec des paramètres, puis résultat par hôte |
| Handler | Tâche différée déclenchée par une notification issue d’un changement |
| Idempotence | Une fois l’état demandé atteint, le même passage ne produit plus de changement |
| FQCN | Nom qualifié, par exemple `ansible.builtin.copy` |
| Rôle et collection | Structure de contenu réutilisable et format de distribution de contenu |
| EE | Image OCI qui fournit l’environnement d’exécution et ses dépendances |
| AppStream et BaseOS | Dépôts RHEL fournissant les applications et les composants de base |
| Contexte SELinux | Étiquette utilisée avec la politique de contrôle d’accès obligatoire |
| PV, VG, LV | Support physique, groupe d’espace, volume logique adressable |

## YAML

```yaml
---
# La racine contient une liste de plays. Le tiret introduit son premier élément.
- name: Lire une variable
  hosts: localhost
  gather_facts: false
  vars:
    # Ce dictionnaire contient un booléen et une liste de chaînes.
    service_config:
      enabled: true
      names: [httpd, chronyd]
  tasks:
    - name: Lire le premier service
      ansible.builtin.debug:
        # Une valeur qui commence par {{ doit être entourée de guillemets YAML.
        msg: "{{ service_config.names[0] }}"
```

Les espaces structurent le document. Alignez les clés d’un même dictionnaire et indentez les éléments sous leur clé. `|` conserve les sauts de ligne et `>` replie les lignes ordinaires. Pour un mode de fichier, préférez la chaîne `'0644'`. Une option booléenne utilise `true` ou `false`.

## Jinja2 et variables

| Expression | Lecture |
| --- | --- |
| `{{ site_port \| int }}` | Convertit la valeur avant de la comparer à un nombre |
| `{{ inventory_hostname }}` | Alias d’inventaire vu par le play |
| `{{ hostvars['web01']['site_name'] }}` | Variable d’un autre hôte, si cette valeur est disponible |
| `result.rc == 0` | Condition sous `when` ou `assert.that`, sans délimiteurs |
| `{{ site_name \| default('laboratoire') }}` | Valeur de repli quand la variable est indéfinie |
| `{% for host in groups['webservers'] %}` | Boucle dans le texte d’un template |

Les variables de connexion peuvent remplacer les paramètres de configuration et les mots-clés du play. Parmi les variables, les defaults de rôle ont une priorité basse. Les variables de groupe puis d’hôte sont surchargées par les variables de play et d’autres catégories plus fortes. `-e` passe en tête des variables. `-u` peut être supplanté par `ansible_user` défini comme variable. Testez les valeurs avec `ansible-inventory --host web01`, puis avec `debug` dans le même play que le problème. [Priorités officielles](https://docs.ansible.com/projects/ansible-core/2.16/reference_appendices/general_precedence.html) · [Priorité des variables](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/playbooks_variables.html)

## Catalogue de départ

| Besoin | Module |
| --- | --- |
| Vérifier SSH et Python | `ansible.builtin.ping` |
| Collecter ou réduire les facts | `ansible.builtin.setup` |
| Gérer un paquet EL | `ansible.builtin.dnf` |
| Piloter un service | `ansible.builtin.service`, `ansible.builtin.systemd_service` |
| Déployer et inspecter un fichier | `ansible.builtin.copy`, `ansible.builtin.stat`, `ansible.builtin.slurp` |
| Générer du texte personnalisé | `ansible.builtin.template` |
| Gérer des comptes | `ansible.builtin.user`, `ansible.builtin.group` |
| Vérifier une réponse HTTP | `ansible.builtin.uri` |
| Appliquer une règle firewalld | `ansible.posix.firewalld`, collection à installer |
| Gérer VG, LV et FS | `community.general.lvg`, `community.general.lvol`, `community.general.filesystem`, collection à installer |
| Monter un FS et gérer fstab | `ansible.posix.mount`, collection à installer |
| Lire ou combiner des variables | `ansible.builtin.include_vars`, `ansible.builtin.set_fact`, `ansible.builtin.debug` |
| Définir les attentes et erreurs | `ansible.builtin.assert`, `ansible.builtin.fail`, `ansible.builtin.wait_for` |
| Mettre à jour un fichier existant | `ansible.builtin.lineinfile`, `ansible.builtin.blockinfile`, `ansible.builtin.replace` |
| Rechercher et collecter | `ansible.builtin.find`, `ansible.builtin.fetch` |
| Gérer dépôts et signatures | `ansible.builtin.yum_repository`, `ansible.builtin.rpm_key` |
| Déployer des clés publiques | `ansible.posix.authorized_key` |
| Paramétrer SELinux | `community.general.sefcontext`, `community.general.seport`, `ansible.posix.seboolean` |
| Déclarer une partition | `community.general.parted` |
| Planifier, restaurer et redémarrer | `ansible.builtin.cron`, `ansible.builtin.unarchive`, `ansible.builtin.reboot` |
| Régler le nom et les variables noyau | `ansible.builtin.hostname`, `ansible.posix.sysctl` |
| Écrire des paramètres INI | `community.general.ini_file` |

## Symptômes fréquents

| Symptôme | Premier contrôle |
| --- | --- |
| `unreachable` | Résolution, route, port, identité SSH et confiance d’hôte |
| `Missing sudo password` | Politique `sudo -l`, utilisateur réellement connecté et `--ask-become-pass` |
| Groupe vide | `ansible-inventory --graph`, fichier lu et patterns entre guillemets |
| Module introuvable | `ansible-galaxy collection list` et version de Core dans le runtime actif |
| Variable inconnue | `type_debug`, priorité, portée et nom exact |
| Changement répété | Paramètres dépendant de l’heure, commande sans garde, handler déclenché au second passage |
| Service accessible en local seulement | Bind, zone firewalld, contexte SELinux, trajet client |

## Préparation

Pendant les dernières séances, utilisez la documentation locale autorisée dans les exercices. Chronométrez la lecture puis commencez par inventorier les hôtes et vérifier leur accès. Après chaque groupe de tâches, observez l’état réel avec une commande native. Gardez du temps pour un deuxième passage, les contrôles de disponibilité et un rejeu sur une base restaurée. Reportez les échecs par compétence dans [PROGRESS.md](../PROGRESS.md).

## Ressources

- Les objectifs publics définissent le périmètre et AU294 documente la cible de formation. [EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux) · [EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) · [AU294](https://www.redhat.com/fr/services/training/au294-red-hat-linux-automation-with-ansible)
- Pour vérifier une option ou un comportement, consultez la série de Core utilisée par le laboratoire, le guide des playbooks, la documentation de Navigator et les rôles système RHEL 10. [Ansible Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/) · [Guide des playbooks](https://docs.ansible.com/projects/ansible-core/2.16/playbook_guide/index.html) · [Navigator](https://docs.ansible.com/projects/navigator/) · [RHEL System Roles](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/automating_system_administration_by_using_rhel_system_roles/index)
- Les travaux pratiques francophones de Stéphane Robert utilisent AlmaLinux 9 et Core 2.18. Vérifiez les paramètres de modules avant d’adapter une technique à 2.16. [Ansible Training](https://github.com/stephrobert/ansible-training)
- RHCE9Vagrant décrit une topologie de six VM RHEL 9. Ses consignes de mise en place se lisent avec la version et la topologie propres à ce dépôt. [RHCE9Vagrant](https://github.com/RedHatRanger/RHCE9Vagrant)
- La deuxième édition vidéo de Sander van Vugt accompagne l’examen de 2023. [Pearson IT Certification](https://www.pearsonitcertification.com/store/red-hat-certified-engineer-rhce-ex294-2nd-edition-9780138271657)
