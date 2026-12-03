# Stations autonomes EX200

## S · Écrire un rapport shell depuis un fichier vide

Créez un script de lecture sans starter. Pour un fichier à deux colonnes séparées par des espaces, imprimez les noms actifs dans l’ordre et le total sous la forme `count=1`. Sur la fixture `sshd active` et `httpd inactive`, attendez `sshd` puis `count=1`. Avec seulement des lignes inactives, attendez `count=0`. Sans fichier lisible, sortez avec le code 2.

1. Distinguez le fichier illisible d’un fichier sans ligne active.
2. Comparez la deuxième colonne exactement et gardez le compteur dans le même processus.

[Correction séparée](solution/revision.md#construction-s)

Effectuez les stations sur les VM du laboratoire après le [TP](02-guided-lab.md). Pour chaque tâche, relevez les observations décrites dans la [matrice](../../EXAM-OBJECTIVES.md#ex200-rhel-10). Faites vérifier l’état final avec une commande distincte de celle qui a modifié la VM.

## A · Outils essentiels

Depuis la session multi-user de `labadmin`, créez et éditez `~/ex294-rhcsa/services.txt` avec exactement `sshd active` et `httpd inactive` sur deux lignes. Fixez le mode à `0640` et conservez `services.hard` et `services.link`. Créez puis déplacez une copie, supprimez la copie déplacée, filtrez le statut exact vers `active.txt` et redirigez une erreur de lecture vers `errors.log`. Produisez et extrayez les archives gzip et bzip2, comparez le contenu avec l’original. Prouvez une connexion SSH vers `web01` et basculez d’identité avec `su -` sur la console. Utilisez une page `man`, une entrée `info` et un fichier sous `/usr/share/doc`.

## B · Logiciels RPM et Flatpak

Ajoutez un dépôt RPM de laboratoire fourni par l’opérateur avec configuration de la vérification GPG. Vérifiez la signature du RPM fourni, installez un paquet absent, relevez son NVR puis retirez-le. Installez également un RPM local signé. Pour RHEL, contrôlez l’accès au CDN avec les dépôts existants si l’abonnement le permet. Ajoutez un dépôt Flatpak approuvé à la portée utilisateur, installez une application, vérifiez l’origine et retirez l’application et le dépôt.

## C · Shell simple

Complétez `~/ex294-rhcsa/report.sh`. Avec un chemin lisible, parcourez les lignes, utilisez une condition pour détecter le champ `active`, récupérez le nombre de correspondances et écrivez sur stdout chaque nom actif puis `count=1` pour le fichier témoin de A. Avec zéro argument ou une source illisible, affichez un message sur stderr et retournez 2.

## D · Système en cours d’exécution

Démarrez `infra01` en `multi-user.target` depuis la console et effectuez un démarrage ponctuel en cible de secours. Utilisez un snapshot et la console pour tester l’interruption contrôlée du démarrage, puis vérifiez le retour normal. Activez un profil tuned, créez un processus témoin et ajustez sa priorité avant de le terminer. Ajoutez au journal le message `ex294-persistent` sous l’identifiant `ex294-assessment`. Configurez la persistance du journal, redémarrez et retrouvez le même message. Arrêtez puis démarrez un service réseau de test, vérifiez le port et transférez un fichier par `scp` vers `web01`. Arrêtez puis démarrez la VM proprement pour terminer.

## E · Disques et systèmes de fichiers

À partir du relevé de console, utilisez uniquement les deux disques d’exercice dédiés et vides. Créez puis retirez une partition témoin GPT. Créez un PV sur une partition et un VG `vg_exam`, puis ajoutez un second PV. Créez des LV XFS, ext4, VFAT et swap. Montez et démontez les trois systèmes de fichiers, montez XFS sur `/srv/ex294-data` par UUID dans `fstab` et activez le swap. Agrandissez XFS et démontrez la conservation d’un fichier témoin. Relevez l’état après reboot. Sur le second disque, créez puis retirez un PV témoin seulement s’il reste une partition d’exercice distincte et non utilisée. Supprimez un LV témoin vide. Sur `web01`, exportez un répertoire de test vers `infra01` seul. Sur le client, testez un montage NFS manuel puis autofs. Diagnostiquez un accès bloqué par le mode d’un répertoire parent.

## F · Exploitation et persistance

Planifiez trois écritures horodatées distinctes avec `at`, cron et un timer systemd. Vérifiez leurs déclenchements avant de retirer les travaux temporaires. Activez un service au démarrage et choisissez la cible `multi-user.target`. Configurez chrony avec la source fournie et relevez la synchronisation effective. Installez ou mettez à jour un paquet depuis la source RPM de B et lisez l’historique. Ajoutez à l’entrée de boot par défaut l’argument temporaire `systemd.show_status=yes`. Vérifiez-le dans `/proc/cmdline` après redémarrage, retirez-le et vérifiez de nouveau.

## G · Réseau

Par console, ajoutez des adresses secondaires IPv4 et IPv6 sur le réseau privé en choisissant deux paires d’adresses libres. Vérifiez la communication des deux familles entre VM, puis configurez un alias local `rhcsa-client`. Activez un service réseau au démarrage et vérifiez son port. Autorisez puis interdisez l’accès à un service de test depuis `web01` avec firewalld. Conservez l’accès SSH opérateur.

## H · Comptes

Créez le groupe `ex294ops` et le compte `examops` membre secondaire de ce groupe. Définissez un mot de passe de laboratoire en interactif et configurez son expiration maximale à 30 jours. Modifiez le commentaire du compte, puis autorisez avec un fichier sudoers validé la seule commande `/usr/bin/id` pour ce groupe. Créez et retirez également un compte et un groupe témoins. Gardez `examops` pour les contrôles.

## I · Sécurité

Ajoutez une règle firewalld runtime puis permanente pour un service de test dans la zone privée, et comparez les deux vues. Avec umask `027`, créez un fichier et un répertoire puis vérifiez leurs modes. Pour un utilisateur témoin, configurez l’accès SSH par clé et comparez l’empreinte d’hôte à celle de la console. Identifiez les contextes d’un processus et d’un fichier, modifiez le contexte d’un fichier d’exercice puis restaurez son contexte par défaut. Attribuez un label HTTP à un port de laboratoire libre et testez un booléen lié à ce service. Sur console isolée et avec snapshot, passez brièvement SELinux en permissif pour observer le mode, puis revenez immédiatement à enforcing. Retirez la règle de port SELinux et rétablissez le booléen initial après preuve.
