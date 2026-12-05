# Autoévaluation · Sillage

Cochez les preuves après les avoir reproduites. Gardez une trace horodatée avec le SHA ou le snapshot et masquez les secrets. Les 166 points ci-dessous correspondent aux revues du barème. Reportez séparément les contrôles d’état du correcteur et ne convertissez pas cette fiche en preuve de correction indépendante.

| Preuve | Geste et observation | Preuve minimale et réussite | Faux positif | Points |
| --- | --- | --- | --- | ---: |
| `configuration-diagnosis` | Lire `ansible --version` et `ansible-inventory --graph` sur la copie cassée et après réparation. | Fichier chargé et hôtes avant/après, avec origine de l’amputation. | Réparer sans conserver de mesure du défaut. | 12 |
| `control-types` | Observer `type_debug` pour la publication et la révision. | Booléen YAML et entier 8 dans l’ordre attendu du flux. | La chaîne `"false"` affichée comme si elle était fausse. | 6 |
| `publication-condition` | Avec le même inventaire, exécuter les variants vrai et faux sur un clone. | Les deux web publient en vrai et le fragment est écarté en faux. | Un faux obtenu par exclusion de groupe. | 12 |
| `task-reuse` | Lancer `ansible-playbook --syntax-check`, puis exercer le chemin qui charge l’inclusion. | Point d’entrée valide et tâches du fragment réellement exécutées. | Se limiter à la syntaxe du playbook appelant. | 12 |
| `registered-result` | Comparer le résultat enregistré du lecteur à la trace rendue. | La trace reflète la lecture de la VM, pas une constante. | Corriger la trace à la main. | 6 |
| `reader-status` | Exercer lecture stable, entrée invalide et panne de lecture inattendue. | Lecture inchangée, code 42 isolé et panne remontée. | Traiter toute erreur comme une entrée à réparer. | 14 |
| `dynamic-recovery` | Fournir une politique invalide puis une réparation impossible sur une fixture jetable. | Relecture réussie après réparation normale, tentative de trace finale dans les deux cas. | Uniquement le chemin valide. | 14 |
| `handlers-replay` | Modifier un paramètre HTTP puis répéter avec les mêmes entrées. | Fragment accepté à la validation, un rechargement puis aucun. | Redémarrage forcé qui masque le handler. | 14 |
| `http-origin` | Vérifier les hôtes virtuels et comparer le fichier d’origine à la réponse HTTP. | Racine imposée et texte distinct réellement servi. | Même texte présent dans la racine par défaut. | 4 |
| `system-role-use` | Relever `rpm -q rhel-system-roles`, ouvrir le README SELinux et observer l’exécution. | Version, tâche du rôle, déclaration persistante et étiquette effective sur la VM. | Un rôle homonyme ou une simple inspection du code. | 18 |
| `installed-role` | Installer l’archive dans un dossier vide avec Galaxy, puis l’invoquer. | Provenance, chemin résolu et reçu produit. | Un rôle préexistant résolu par le chemin global. | 8 |
| `diagnosis` | Consigner symptôme, mesure, cause et correction pour chaque couche. Lire `journalctl -u httpd` ou relever le processus. | Mesures comparables avant et après pour configuration, service, pare-feu, SELinux, montage et sysctl. | Liste de commandes sans résultats ni lien avec les symptômes. | 14 |
| `bash-receipt` | Lancer `bash -n` puis donner au script un fichier courant, un absent et un périmé. | Codes 0, 2 et 3, avec la distinction expliquée. | Utiliser le code retour de `echo` après le script. | 14 |
| `convergence` | Rejouer sur tout le parc réparé, puis lancer les sondes d’état. | Trois alias sans changement ni échec, handler silencieux et état correct. | Un play vide ou une sélection partielle. | 8 |
| `reconstruction` | Restaurer `exam08-sillage-broken`, réappliquer les livrables et vérifier à nouveau. | Snapshot initial attesté, mêmes ressources et tous les résultats attendus. | Rejouer sur le snapshot réparé. | 10 |
