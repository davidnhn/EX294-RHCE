# Examen 08 · Reprendre le relais Sillage

**Durée** 240 minutes. **Barème** 300 points. **19 tâches.**

[Fiche d’autoévaluation](self-assessment.md)

L’infrastructure doit publier son état et relire le flux d’infra01 après une reprise incomplète. Le candidat reçoit une copie de travail dégradée, le script d’observation, l’archive du rôle local, les adresses et la confiance SSH attestées par console. Le parc part de `exam08-sillage-broken`. Les paquets de base, les collections et le RPM RHEL System Roles sont remis par l’opérateur dans les dépôts ou le runtime local approuvés.

Travaillez uniquement sur le contrôleur jetable et les trois VM. Gardez SELinux enforcing, les accès d’administration et le périmètre des zones du laboratoire. Le trajet d’export utilise uniquement les adresses privées de la séance. Aucun disque d’exercice n’est à modifier. Les valeurs d’entrée cassées reproduisent des erreurs de pratique, et les preuves se gardent hors du snapshot restauré.

| Tâche | Résultat demandé | Points |
| --- | --- | ---: |
| 08-A | Rétablir la configuration active du contrôleur et la sélection exacte de `web01`, `web02` et `infra01`. Expliquer l’origine de l’inventaire amputé. | 12 |
| 08-B | Rendre le réglage de publication strictement booléen. La révision de la politique est l’entier 8, pas une chaîne. | 12 |
| 08-C | Restreindre la publication aux deux web et montrer sur un clone qu’un réglage faux écarte réellement ce travail. | 12 |
| 08-D | Restructurer le point d’entrée pour charger à l’exécution le fragment de publication sélectionné et organiser les étapes communes sans dépendre d’un fichier manquant. | 12 |
| 08-E | Exécuter le lecteur de politique et exploiter sa sortie et son résultat pour construire `/var/tmp/ex294-08/audit` avec `profile=service` sur les trois nœuds. | 18 |
| 08-F | Définir les règles de changement et d’échec du lecteur. Une lecture réussie est inchangée et le code 42 désigne une entrée réparable. Un problème d’exécution inattendu doit rester visible. | 14 |
| 08-G | Structurer la récupération en trois temps dans le playbook. Une entrée invalide déclenche la réparation et sa relecture. Le passage final tente toujours d’écrire la trace d’observation, y compris si la réparation échoue. | 14 |
| 08-H | Valider le fragment Apache avant installation. Un changement du fragment déclenche le rechargement. Comparer à un passage identique qui ne le déclenche pas. | 14 |
| 08-I | Apache est actif et activé sur les deux web. `/sillage-status.txt` retourne `Sillage opérationnel sur ALIAS`. Le contenu provient de `/srv/sillage-www/status.txt`. | 18 |
| 08-J | Autoriser `http` dans `internal` et retirer l’autorisation erronée de `public`, en runtime et en permanent. Le trajet privé atteint les deux serveurs web. | 16 |
| 08-K | Garder enforcing et le type `httpd_sys_content_t` sur le fichier web, avec une déclaration persistante pour la racine Sillage. | 16 |
| 08-L | Rétablir la politique et restaurer l’étiquetage avec le rôle système SELinux fourni par Red Hat. Montrer la documentation locale de ce rôle et l’effet de son invocation. | 18 |
| 08-M | Activer le serveur NFS. Publier `/srv/sillage-feed` en lecture seule et `root_squash` pour les deux seules adresses des web. `index.notice` contient `Flux Sillage rétabli`. | 16 |
| 08-N | Monter sur les deux web `IP_INFRA01:/srv/sillage-feed` en NFS v4 et lecture seule sur `/mnt/sillage-feed`. Remplacer l’ancien chemin dans fstab et relire le bon fichier après reboot. | 18 |
| 08-O | Rétablir `vm.vfs_cache_pressure=90` effectif, déclaré de façon persistante et contrôlé après reboot. | 14 |
| 08-P | Installer le rôle `sillage_receipt` depuis l’archive fournie et l’invoquer pour rendre `/var/tmp/ex294-08/receipt` avec `reprise=sillage-8` sur les trois VM. | 18 |
| 08-Q | Rendre un diagnostic qui associe symptôme, mesure, cause et correction à la configuration, au service, aux règles, au contexte, au montage et au sysctl. Inclure une mesure du processus ou du journal du service. | 14 |
| 08-R | Expliquer le comportement du script Bash de vérification du reçu, puis démontrer sa syntaxe et les résultats pour un reçu valide, absent et périmé. | 14 |
| 08-S | Contrôler le rejeu sans modification, le service, le contexte, NFS, le reçu et sysctl après reboot. Reconstruire la réparation depuis `exam08-sillage-broken` avec la soumission seule. | 30 |

Rendez les fichiers corrigés, les dépendances hors ligne, l’entrée exécutable et le diagnostic. Les sorties de test ne contiennent aucun identifiant sensible. Vérifiez que le deuxième passage sur le parc réparé garde le même contenu et ne déclenche pas le handler. Les étapes de reboot et de restauration sont opérées après la remise.

Prévoyez 25 minutes pour reproduire et noter les symptômes, 85 pour la logique Ansible et le service, 65 pour le réseau et la persistance, puis 65 pour la reconstruction, le diagnostic et la marge. Changez une couche à la fois pour garder une cause observable.
