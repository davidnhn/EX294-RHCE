# TP · Étalonner le diagnostic

## Isoler une erreur de sélection dans un fichier temporaire

Sous Linux ou WSL, créez un fichier temporaire avec les deux lignes du TP ci-dessous. Prédisez le comportement d’une recherche de `active` sans ancre et d’un test de colonne exacte. Lancez `bash projects/01-rhcsa-assessment/tests/check-report.sh projects/01-rhcsa-assessment/solution/report.sh /chemin/du/fichier`. Lisez aussi le résultat du script sans argument et son code. Les stations à privilèges continuent sur `infra01`.

## Stations sur VM

1. Sur `infra01`, confirmez avec `cat /etc/ex294-lab-id` que vous disposez de la bonne VM. Installez avant la séance les outils de diagnostic disponibles via les dépôts de la distribution. Relevez les NVR des paquets utilisés et séparez l’installation de la séance notée.

   ```bash
   sudo dnf install at cronie chrony tuned httpd lvm2 xfsprogs e2fsprogs dosfstools \
     parted nfs-utils autofs flatpak bzip2 firewalld policycoreutils-python-utils
   sudo systemctl enable --now firewalld
   ```

   Vérifiez depuis `control` que SSH reste accessible sur l’interface privée. Copiez le dossier de ce projet vers le dossier personnel de `labadmin` sur `infra01` pour accéder aux scripts. Préparez `web01` avec `nfs-utils` si vous réalisez la partie NFS. Rassemblez un RPM signé de test, une source RPM approuvée, une application Flatpak d’un dépôt approuvé et une source NTP joignable. Pour une session hors ligne, l’opérateur conserve ces ressources sur le réseau privé ou note les stations à replanifier. Prenez le snapshot `01-assessment` de `infra01`.
2. Créez dans votre dossier personnel un répertoire `ex294-rhcsa` en mode `0750` et un fichier `services.txt`, contenant une ligne `sshd active` et une ligne `httpd inactive`. Retrouvez la syntaxe de `grep -x` avec `man grep`, filtrez la ligne active, puis vérifiez que le filtre rejette le mot `inactive`.
3. Créez un lien physique et un lien symbolique vers le fichier. Comparez les inodes avec `stat -c '%i %n'`. Renommez un lien physique. Observez la différence entre le nom visé par le lien symbolique et l’inode partagé avec le lien physique.
4. Copiez [report.sh](starter/report.sh) vers `~/ex294-rhcsa/report.sh`. Utilisez `bash -n` pour contrôler la syntaxe. Comparez `bash report.sh services.txt` et `bash report.sh`, en lisant `$?` immédiatement après chaque commande. Complétez le script à la station C.
