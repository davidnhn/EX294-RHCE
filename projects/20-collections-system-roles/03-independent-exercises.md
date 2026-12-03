# Exercices autonomes

[Déploiement D · Installer un rôle autonome et exercer deux RHEL System Roles](07-deployment.md)

## S · Créer un appel autonome à un rôle de collection

Dans un dossier temporaire, installez l’artefact local du projet. Depuis un play vide, appelez le rôle pour écrire `notice.txt` avec le texte `Collection testée`. Prouvez la version `1.0.0`, le chemin de chargement, le texte exact du fichier et `changed=0` au deuxième passage.

1. La construction et l’installation précèdent l’exécution du play.
2. Fixez le chemin d’installation et celui de sortie indépendamment.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Rôle autonome

Depuis le projet 19, empaquetez le rôle sans dépendance `ex294_catalog_base` avec `tar -C projects/19-custom-roles/solution/roles -czf .lab/20/catalog-base.tar.gz ex294_catalog_base`. Créez un requirements de rôle dans .lab/20 avec `src: file:///chemin/absolu/catalog-base.tar.gz` et `name: ex294_catalog_base`. Installez avec `ansible-galaxy role install -r LE_FICHIER -p .lab/20/roles`, puis invoquez avec ce dossier ajouté à ANSIBLE_ROLES_PATH.

## E2 · Contenu local de collection

Installez la collection dans une racine d’exercice distincte avec `-p .lab/20/collections`, puis indiquez `ANSIBLE_COLLECTIONS_PATH`. Exécutez la notice avec un autre message et contrôlez le module ini_file.

## E3 · Rôle système et preuve de fonctionnement

Sélectionnez une source NTP approuvée joignable. Relevez le fichier de documentation, exécutez le rôle de temps et vérifiez la source effective et l’état de synchronisation.

Recherche hors ligne. Consultez `ansible-galaxy collection list`, `ansible-doc -t role labops.training.notice` et les README livrés avec le RPM System Roles.
