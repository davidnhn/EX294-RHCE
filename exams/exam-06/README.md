# Examen 06 · Mise en service du contrôleur Aurore

**Durée** 240 minutes. **Barème** 300 points. **19 tâches.**

[Fiche d’autoévaluation](self-assessment.md)

L’équipe Aurore reprend la distribution de notices entre deux relais et un collecteur. L’opérateur remet le chemin du bare local, le poste de contrôle jetable, les trois adresses privées, les empreintes d’hôtes attestées, un moyen de bootstrap et l’archive Galaxy. Les trois VM sont en `03-ready` et ne contiennent aucun fichier `/var/tmp/ex294-06`. Le venv, VS Code, ses extensions et l’image locale du Dev Container sont préparés. Le répertoire de travail du candidat est vide.

Travaillez uniquement sur le bare et les trois VM annoncées. Conservez la vérification d’hôte et l’accès de l’opérateur. Un agent de séance et une clé distincte restent hors de Git. Aucun accès Internet n’est nécessaire. Les seules aides de simulation sont la documentation locale autorisée et les ressources remises. Les points et la durée sont pédagogiques.

| Tâche | Résultat demandé | Points |
| --- | --- | ---: |
| 06-A | Cloner le bare annoncé et identifier le commit initial et la destination locale. | 12 |
| 06-B | Travailler dans `atelier/aurore` à partir de `main`. | 8 |
| 06-C | Créer une configuration Ansible avec inventaire par défaut, vérification d’hôte et chemin de collections du workspace. Montrer le fichier actif sans surcharge d’environnement. | 18 |
| 06-D | Construire un inventaire statique contenant exactement `web01` et `web02` dans `webservers`, `infra01` dans `infrastructure` et ces groupes dans `managed`. | 18 |
| 06-E | Régler Navigator pour stdout, runtime natif, politique de tirage `never` et artefacts conservés localement. Montrer les réglages effectifs. | 16 |
| 06-F | Comparer les trois empreintes aux références opérateur et montrer le refus si la confiance manque, avec fichier de test séparé. | 12 |
| 06-G | Générer et distribuer une clé de laboratoire. Montrer trois connexions avec cet agent et sans utiliser la clé de bootstrap. | 18 |
| 06-H | Vérifier la connexion Ansible à chaque alias et mesurer l’identité privilégiée attendue `0`. | 12 |
| 06-I | Avec Navigator et l’aide locale, trouver de quoi produire un fichier exact et en vérifier le mode. Relever les types et une sortie utile de chacun des deux outils, puis les utiliser sur le marqueur. | 16 |
| 06-J | Installer exactement la collection `labops.training:1.0.0` fournie, invoquer son rôle de notice et publier `/var/tmp/ex294-06/notice.txt` avec `Aurore ALIAS aurore-6`. | 18 |
| 06-K | Construire un point d’entrée rejouable qui écrit `/var/tmp/ex294-06/fonction` sur les trois VM avec `fonction=aiguillage` sur les relais et `fonction=collecte` sur infra01. | 18 |
| 06-L | Publier `/var/tmp/ex294-06/relais` uniquement sur les deux web, root:root et 0640, avec `relais=ALIAS`. | 18 |
| 06-M | Reproduire sur une copie de travail le cas où l’inventaire par défaut n’est pas chargé. Relever l’origine du réglage, corriger la copie et comparer les cibles sélectionnées. | 12 |
| 06-N | Exécuter le point d’entrée distant avec Navigator natif et montrer les alias et le résultat dans l’artefact. | 20 |
| 06-O | Depuis VS Code, contrôler les réglages de Navigator dans le terminal intégré. Ouvrir le workspace dans le Dev Container préchargé et y exécuter une sonde locale qui relève Core 2.16.15 et le workspace. | 16 |
| 06-P | Examiner le diff indexé et créer un commit ne contenant que les livrables et leurs entrées autorisées. | 12 |
| 06-Q | Depuis l’interface de VS Code, publier la branche vers le bare autorisé et relever le SHA distant. | 18 |
| 06-R | Récupérer la branche dans un second clone, réinstaller les ressources locales nécessaires et rejouer le point d’entrée depuis cet emplacement. | 15 |
| 06-S | Montrer un second passage sans modification, les fichiers préservés après reboot et une reconstruction sur `03-ready` à partir du dépôt et des ressources annoncées. | 23 |

Rendez le SHA de la branche, les configurations et le playbook, le mode opératoire de rejeu depuis le bare et des preuves courtes des tâches de contrôle. Les preuves graphiques sont prises sur un écran qui ne montre aucun secret. Les fichiers contiennent une fin de ligne. L’opérateur conserve les captures et lance le reboot et la restauration.

Répartissez le temps en quatre blocs. Prenez 30 minutes pour préparer et tester les accès, 95 pour rendre la configuration et les plays reproductibles, 60 pour les runtimes et Git, puis 55 pour le rejeu, la remise et la marge. Notez le premier contrôle défaillant avant de modifier plusieurs couches.
