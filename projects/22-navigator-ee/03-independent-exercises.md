# Exercices autonomes

## R1 · Configurer deux modes dans un projet vierge

Depuis un fichier `ansible-navigator.yml` vide et un `ansible.cfg` séparé, créez un projet local avec l’alias `localhost` et une sonde qui affiche le Python et l’alias. Prouvez le mode stdout, la configuration Core effectivement lue et la vérification d’hôtes active. Enregistrez un artefact dans le dossier du TP et retrouvez le même résultat en le rejouant. Ouvrez ensuite la sonde en mode interactif. Avec l’image disponible, comparez le runtime conteneurisé à la même sonde.

1. Identifiez les réglages qui appartiennent à Navigator puis ceux que Core doit lire.
2. Affichez les paramètres effectifs et cherchez comment sélectionner l’artefact avec l’aide de `run` et de `replay`.

[Correction du projet vierge](solution/runtime-config.md)

## R2 · Livrer une version depuis deux runtimes

Depuis un playbook vide, déployez sur web01 et web02 un fichier `/var/tmp/ex294-22-runtime.txt` en `0644`, `root:root`, qui contient `release=atelier-v1` et l’alias sur deux lignes terminées par un saut. Écrivez un second play qui compare le contenu et les attributs. Démontrez le même état depuis le runtime natif et depuis l’EE, puis la transition vers `atelier-v2` et un rejeu sans changement. Les prérequis comprennent le garde du laboratoire, l’agent dédié et les empreintes des VM vérifiées en console.

1. Déterminez les fichiers et accès à transmettre au conteneur avant de lancer une écriture.
2. Gardez les paramètres identiques pour comparer les runtimes. Vérifiez le fichier sur l’hôte à partir d’une lecture séparée.

[Correction distante](solution/remote.md)

## S · Créer une sonde de runtime depuis un play vide

Écrivez un play local qui affiche la série de Core, son interpréteur et l’alias cible. Lancez-le avec Navigator natif. Donnez la configuration effectivement chargée et prouvez `localhost` et Core `2.16`. Si le moteur et l’image sont disponibles, refaites dans l’EE et comparez la provenance du Python et des collections.

1. Affichez la configuration effective avant d’interpréter le résultat du play.
2. Utilisez les variables intégrées du contrôleur et le nom choisi dans l’inventaire.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Distinguer contrôleur et image

Comparez la sortie de ansible --version à celle du play lancé en EE. Comparez les chemins de Python et le résultat de Navigator settings.

## E2 · Rechercher un autre module

Trouvez `ansible.posix.firewalld` et ses options dans l’image après coupure de la connexion externe. Comparez avec `podman run --rm localhost/ex294-ee:2.16.15 ansible-doc -s ansible.posix.firewalld`.

## E3 · Registre et disponibilité

Sauvegardez l’image localement, rechargez-la avant une séance hors ligne et comparez son ID. Si vous avez accès à un EE AAP 2.6, comparez le digest et les collections depuis le registre Red Hat.

Recherche hors ligne. Consultez `ansible-navigator run --help`, `ansible-navigator doc` et `podman image inspect`.
