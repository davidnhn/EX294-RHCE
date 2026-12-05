# Modèle de cours Ansible

Le [parcours entreprise en dix étapes](../projects/24-enterprise-infrastructure/solution/enterprise/parcours.md) applique le modèle à plusieurs rôles coordonnés. L’apprenant prédit la portée des variables, construit les dépendances en ordre, contrôle l’état depuis une copie indépendante et repart d’un workspace presque vide. L’[atelier de résolution](../projects/24-enterprise-infrastructure/solution/enterprise/variables.md) rend visibles les priorités avant la première connexion SSH.

Les projets [04](../projects/04-yaml-first-playbooks/README.md), [05](../projects/05-variables-facts/README.md) et [06](../projects/06-loops-conditionals/README.md) forment une progression. On observe d’abord un fichier qui converge, puis la provenance des données et enfin la sélection répétée par hôte et par élément.

| Étape | Travail de l’apprenant |
| --- | --- |
| 1. Comprendre la notion | Identifier le problème, les entrées, les types, la cible et l’état souhaité. |
| 2. Prédire le résultat | Écrire les valeurs et cibles attendues, y compris les tâches omises. |
| 3. Exécuter un exemple commenté | Suivre le rendu sur le contrôleur, l’action sur la cible et le retour du module. |
| 4. Modifier l’exemple | Changer une entrée à la fois et expliquer l’écart avec la prédiction. |
| 5. Construire depuis un fichier vide | Partir du résultat attendu, choisir les outils avec l’aide locale et conserver les preuves. |
| 6. Diagnostiquer une erreur | Localiser l’étape en défaut à partir d’un type, d’un code retour ou d’un état lu. |
| 7. Vérifier l’état réel et l’idempotence | Faire une lecture indépendante et rejouer à entrées et cibles constantes. |
| 8. Réviser sans consulter la solution | Expliquer et reconstruire de mémoire, puis comparer aux réponses séparées. |

| Page | Contenu et preuve attendus |
| --- | --- |
| `01-theory.md` | Partir d’un besoin concret. Montrer la syntaxe minimale, les rôles des mots-clés et une sortie. Pour chaque expression composée, noter l’entrée, les formes intermédiaires et la valeur finale. Relier une erreur fréquente à sa cause et donner la commande de documentation hors ligne. |
| `02-guided-lab.md` | Faire prédire un type, une cible ou un changement, puis exécuter le micro-TP et comparer la sortie à la prédiction. Ajouter ensuite une seule difficulté à la fois. Terminer sur un état à observer par une lecture indépendante. |
| `03-independent-exercises.md` | Donner une tâche à refaire seul et une preuve mesurable. La construction autonome part d’un fichier vide ou, pour une station d’infrastructure, d’une fiche d’observations vide. Les indices viennent après le résultat attendu. |
| `06-cheatsheet.md` | Réunir les commandes de recherche hors ligne, les pièges et les questions de compréhension active. |
| `solution/revision.md` | Séparer la correction de construction et les réponses aux questions. |

Dans les exemples, expliciter qui lit ou rend les données, où le module agit et quand apparaît une variable. Une tâche idempotente se démontre en observant l’état puis en répétant la même demande. Inclure un cas qui révèle une erreur ou une limite, comme le booléen transmis en texte ou la connexion réussie suivie d’une condition d’attente fausse.

Les micro-TP de référence s’exécutent sous Linux ou WSL sur l’inventaire local fourni, sans élévation. Les TP d’intégration utilisent les VM, l’inventaire et les gardes du laboratoire. Le [journal](validation.md) attribue chaque preuve à son environnement.

**HIGH** correspond à une compétence à reproduire seul. **MEDIUM** indique un usage autonome avec l’aide locale. **LOW** signale un approfondissement du parcours. Les niveaux suivent la [matrice des objectifs](../EXAM-OBJECTIVES.md) et expriment une priorité d’apprentissage. [Objectifs publics EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux)

## État des 25 projets

Chaque ligne indique un cours refondu et son exercice S. Les 25 fiches de révision proposent chacune cinq questions et un corrigé séparé dans `solution/revision.md`. Les preuves locales ci-dessous s’ajoutent aux contrôles de syntaxe, de lint et de liens. Les manipulations sur les VM RHEL 10 restent **BLOCKED**.

| Projet et énoncé | Notions enseignées | Construction S | Preuve locale disponible |
| --- | --- | --- | --- |
| [00 · Laboratoire](../projects/00-lab-environment/03-independent-exercises.md) | Contrôleur, cible, réseau privé, identité, snapshots | Dossier de preuve de la topologie | Refus du reboot sans confirmation |
| [01 · RHCSA](../projects/01-rhcsa-assessment/03-independent-exercises.md) | Codes retour, colonnes, état runtime et persistant | Rapport shell | Sortie active, refus d’un appel sans fichier |
| [02 · Configuration](../projects/02-ansible-configuration/03-independent-exercises.md) | Source de configuration, inventaire et commandes ad hoc | Inventaire local à deux alias | Parité INI/YAML, motif, variable et ping local |
| [03 · SSH](../projects/03-ssh-bootstrap/03-independent-exercises.md) | Clés d’hôte et client, Python, sudo | Audit d’identité du processus | Garde sur cible invalide et rejet sudoers |
| [04 · YAML](../projects/04-yaml-first-playbooks/03-independent-exercises.md) | Types et blocs, copie et idempotence | Page locale avec preuve du mode et du contenu | Assertions YAML, lecture et rejeu |
| [05 · Variables](../projects/05-variables-facts/03-independent-exercises.md) | Précédence, facts, booléens et accès aux dictionnaires | Diagnostic d’une valeur inattendue | Conditions réelles, affichage de priorité, rapport JSON |
| [06 · Boucles](../projects/06-loops-conditionals/03-independent-exercises.md) | Conditions, filtres, `register` et `until` | Sélection par alias et preuve des omissions | Deux alias, réussite à la troisième tentative et échec borné |
| [07 · Erreurs](../projects/07-error-handling/03-independent-exercises.md) | Codes retour, `block/rescue/always`, drapeaux | Reprise d’un candidat JSON | Deux profils et reprise observée |
| [08 · Handlers](../projects/08-handlers-services/03-independent-exercises.md) | Notification, déduplication et rechargement | Handler commun à deux fragments | Un handler à la création, zéro changement au rejeu |
| [09 · Fichiers](../projects/09-files-jinja2/03-independent-exercises.md) | Rendu, édition ciblée, collecte | Catalogue et fichier hérité | Octets du catalogue, ligne préservée et rejeu |
| [10 · Réutilisation](../projects/10-playbook-reuse/03-independent-exercises.md) | Imports, inclusion et tags | Point d’entrée et fragment paramétrable | Sélection statique et dynamique contrôlée |
| [11 · Paquets](../projects/11-packages-repositories/03-independent-exercises.md) | RPM, dépôt, GPG et DNF | Contrôle d’installation et de source | Contrôles de sources |
| [12 · Comptes](../projects/12-users-groups/03-independent-exercises.md) | Groupes, modes, clés et délégation | Audit de l’identité et du dossier partagé | Contrôles de sources |
| [13 · Web et systemd](../projects/13-web-systemd/03-independent-exercises.md) | Vhost, requête nommée, unité oneshot | Sonde HTTP et preuve systemd | Contrôles de sources |
| [14 · Pare-feu et SELinux](../projects/14-firewalld-selinux/03-independent-exercises.md) | Écoute, zone, port et contexte | Contrôle réseau et SELinux | Contrôles de sources |
| [15 · LVM](../projects/15-storage-lvm/03-independent-exercises.md) | Identité, PV/VG/LV, montage et extension | Relevé du disque jusqu’au témoin | Régressions du garde et validation de la taille |
| [16 · NFS](../projects/16-nfs-network/03-independent-exercises.md) | Exports, montages et autofs | Preuve en deux plays, serveur et clients | Fixtures de rejet d’exports rw ou trop permissifs |
| [17 · Sauvegarde](../projects/17-backup-scheduling/03-independent-exercises.md) | Archive déterministe, restauration, cron et timer | Rapport de restauration | Archive créée, rejouée, modifiée et restaurée |
| [18 · Socle](../projects/18-system-baseline/03-independent-exercises.md) | Hostname, chrony, sysctl et persistance | Contrôle avant et après reboot | Contrôles de sources |
| [19 · Rôles](../projects/19-custom-roles/03-independent-exercises.md) | Arborescence, defaults, vars et dépendances | Rôle local de catalogue | Profils `training` et `campus`, schéma stable |
| [20 · Collections](../projects/20-collections-system-roles/03-independent-exercises.md) | Modules, plugins, rôles, FQCN et Galaxy | Appel d’un rôle installé depuis un tarball | Construction, installation isolée et rejeu du rôle |
| [21 · Vault](../projects/21-ansible-vault/03-independent-exercises.md) | Fichier/valeur chiffrés, rotation et traces | Consommateur local protégé | Déploiement chiffré, rekey et contrôle du diff |
| [22 · Navigator](../projects/22-navigator-ee/03-independent-exercises.md) | Runtime natif, EE figé, collections, montages et SSH | Configurer les runtimes et livrer un fichier distant | Sonde native et OCI, artefact et diagnostics |
| [23 · Git et éditeur](../projects/23-git-vscode/03-independent-exercises.md) | Clone, index, commit et Dev Containers | Configurer le workspace et publier un play | SHA du bare, second clone et exécution dans le Dev Container |
| [24 · Synthèse](../projects/24-enterprise-infrastructure/03-independent-exercises.md) | Reconstruction, convergence et persistance | Point d’entrée et validation multi-hôtes | Sources et tests génériques du contrôle de convergence |

Les nouveaux micro-TP exécutables sont sous `micro-labs/` dans les projets 07 à 10, 19 et 21. Les projets 04 à 06 enrichissent les micro-TP de référence, avec un play de transition séparé dans 06. Le projet 17 utilise le script d’archive existant avec des fixtures temporaires.

Les micro-TP qui reçoivent un chemin d’écriture importent le [garde de périmètre local](../lab/tasks/assert-local-workdir.yml). Créez le dossier par `work=$(mktemp -d)`, puis passez ce chemin absolu dans la variable du TP. Si vous créez un sous-dossier, donnez-lui le mode `0700`. Le contrôle vérifie la connexion locale, la propriété, le mode et la résolution du chemin sous le répertoire temporaire, puis refuse les liens et fichiers spéciaux. Réutilisez le même répertoire pour mesurer la convergence.

## Périmètre des travaux suivants

Les [scénarios de déploiement D](scenarios.md) du lot 3 prolongent le modèle par des constructions autonomes, des corrections exécutables et des mesures indépendantes.

Le lot 4 ajoute des exercices de configuration depuis un fichier vide et des preuves séparées pour chaque environnement. Le [cours Navigator et EE](../projects/22-navigator-ee/07-runtimes.md) distingue les deux configurations et suit les montages jusqu’à la VM. L’[atelier Git et workspace](../projects/23-git-vscode/07-workspace.md) relie le terminal de développement, le commit publié et le résultat d’un second clone. Le [journal](validation.md) attribue chaque réussite à son runtime.

Le lot 5 propose deux séances de [pratique hors ligne](offline.md). En formation, l’apprenant part d’un besoin, cherche dans les aides locales et compare sa preuve au corrigé après le temps imparti. En simulation, il suit les aides autorisées par les consignes applicables et conserve seulement la preuve produite dans l’environnement de travail. L’installation et les contrôles se rejouent dans un espace réseau isolé.

| Lot | Travail restant selon le programme V2 |
| --- | --- |
| 8 | Étendre les fonctionnalités de la synthèse 24. |
| 9 | Valider les scénarios sur RHEL 10, harmoniser le dépôt RPM avec le projet 11 et vérifier le verrouillage de la version mineure des VM et des dépôts. |

Le [journal de validation](validation.md) sépare les exécutions locales et les contrôles d’intégration.
