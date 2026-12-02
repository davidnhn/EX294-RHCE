# Corrigé des stations

Les commandes supposent un snapshot et le périmètre défini dans le [TP](../02-guided-lab.md). Adaptez les sources de paquets, noms de profils et identifiants de disque aux ressources fournies par l’opérateur.

## A et C · Fichiers et shell

```bash
mkdir -p -m 0750 ~/ex294-rhcsa
cd ~/ex294-rhcsa
printf '%s\n' 'sshd active' 'httpd inactive' > services.txt
chmod 0640 services.txt
ln services.txt services.hard
ln -s services.txt services.link
cp services.txt pending.txt
mv pending.txt copied.txt
rm copied.txt
grep -E '^[^ ]+ active$' services.txt > active.txt
cat nonexistent 2> errors.log
tar -czf services.tar.gz services.txt
tar -cjf services.tar.bz2 services.txt
tar -xOzf services.tar.gz services.txt | cmp - services.txt
tar -xOjf services.tar.bz2 services.txt | cmp - services.txt
stat -c '%i %a %n' services.txt services.hard
readlink services.link
```

`grep` utilise une ancre de fin de ligne pour éviter les correspondances partielles. `tar -xO` permet la comparaison via stdout. Testez `ssh labadmin@192.168.56.11 hostname`, `su -`, `man grep`, `info coreutils` et le contenu du répertoire désigné par `rpm -qd bash`. Le [script corrigé](report.sh) capture une sortie de commande pour normaliser les lignes CRLF de Windows puis conserve le compteur avec une redirection sur la boucle. Testez-le aussi sur un fichier vide.

## B · Paquets

Placez le fichier `.repo` préparé par l’opérateur dans `/etc/yum.repos.d/` après avoir comparé sa baseurl et l’empreinte de sa clé. Exigez `gpgcheck=1` et vérifiez avec `dnf repolist`. Après avoir obtenu la clé par le canal opérateur, utilisez `rpmkeys --checksig --verbose paquet.rpm` et exigez une signature reconnue. Comparez `rpm -q NOM` avant `dnf install NOM`, après, puis après `dnf remove NOM`. Pour un fichier local, lancez `dnf --setopt=localpkg_gpgcheck=1 install ./paquet.rpm`. `flatpak --user remote-add` reçoit le nom et le fichier de dépôt approuvé. Utilisez ensuite `flatpak --user install NOM_DEPOT ID_APPLICATION`, `flatpak --user list --columns=application,origin`, `flatpak --user uninstall ID_APPLICATION` et `flatpak --user remote-delete NOM_DEPOT`.

## D · Démarrage, processus et journal

Sur console, utilisez la sélection GRUB ponctuelle avec `systemd.unit=rescue.target`, puis redémarrez normalement. Pour la récupération, suivez le chapitre RHEL de récupération locale avec le snapshot, revenez en boot normal et comparez `systemctl is-active multi-user.target`. Pour la priorité, lancez `nice -n 10 sleep 300 &`, mémorisez `$!`, examinez `ps -o pid,ni,comm -p "$pid"`, utilisez `renice 15 -p "$pid"` puis terminez ce PID. Utilisez `tuned-adm list`, `tuned-adm profile balanced` et `tuned-adm active`, après démarrage de `tuned`.

Dans un drop-in `/etc/systemd/journald.conf.d/ex294.conf`, configurez la section `[Journal]` avec `Storage=persistent`. Redémarrez journald et lancez `logger -t ex294-assessment ex294-persistent`. Comparez `journalctl -t ex294-assessment --boot=-1` après reboot. Pour le transfert, comparez `sha256sum` localement et sur le client. Pour l’arrêt d’un service réseau, utilisez un service de test comme Apache et `ss -ltn`. Conservez sshd disponible.

## E · Stockage

1. Depuis la console, croisez `findmnt -no SOURCE /`, `lsblk -o NAME,PATH,TYPE,SIZE,FSTYPE,MOUNTPOINTS,SERIAL` et les identifiants stables. Avant `parted`, vérifiez avec `wipefs --no-act` que le disque sélectionné est celui du snapshot d’exercice, vide et sans accès en cours. Vérifiez aussi l’arbre de périphériques et les volumes LVM existants. Si un résultat est ambigu, revenez au snapshot et identifiez les disques depuis l’hyperviseur.
2. Sur les disques d’exercice identifiés, utilisez `parted` avec la table GPT et des limites alignées en MiB. Créez une partition pour chaque PV retenu. Utilisez les chemins de partition stables obtenus après relecture. `pvcreate PARTITION1`, `vgcreate vg_exam PARTITION1`, `pvcreate PARTITION2` et `vgextend vg_exam PARTITION2` donnent un VG sur deux PV. Gardez assez d’extents libres pour l’extension.
3. Créez des LV de 1 Gio pour XFS, ext4 et VFAT et un LV de 512 Mio pour swap. Avec `mkfs.xfs`, `mkfs.ext4`, `mkfs.vfat` et `mkswap`, ciblez uniquement ces nouveaux LV. Créez les points de montage. Utilisez `blkid` pour renseigner `fstab` avec l’UUID du XFS et du swap, vérifiez `findmnt --verify`, lancez `systemctl daemon-reload`, montez le chemin de laboratoire et faites `swapon -a`. Contrôlez `swapon --show`.
4. Déposez un fichier témoin et conservez son empreinte. Pour agrandir le XFS, augmentez le LV XFS de 512 Mio avec `lvextend` puis lancez `xfs_growfs /srv/ex294-data` sur le montage actif. Vérifiez `lvs`, `df -hT`, le témoin et le montage après reboot. Pour les suppressions, préparez un LV et un PV témoins séparés. Détachez et démontez les ressources concernées. Confirmez que le PV témoin n’appartient à aucun VG avant `pvremove`.
5. Pour NFS, servez un dossier de données de test depuis `web01`. Dans `/etc/exports.d/ex294.exports`, limitez l’export à `192.168.56.13(ro,sync,root_squash)`, activez `nfs-server` avec `systemctl enable --now nfs-server`, appliquez avec `exportfs -rav` et autorisez le service NFS uniquement dans la zone privée. Testez le montage manuel avec NFSv4, puis retirez-le. Dans une carte indirecte autofs, mappez une clé vers `192.168.56.11:/srv/ex294-share`. Démarrez autofs et accédez à la clé avant de vérifier la source via `findmnt`. Un `namei -l chemin` révèle les droits de traversée manquants.

## F et G · Temps, boot et réseau

Pour at, lancez `at now + 1 minute` après le démarrage de `atd` et entrez une commande `date` vers un fichier témoin. Pour cron, utilisez `crontab -e`, une entrée d’une minute et un chemin absolu. Pour systemd, créez une unité oneshot dont `ExecStart` écrit dans le journal et un timer associé utilisant `OnActiveSec=1min`. Activez le timer, puis vérifiez la trace avec `journalctl -u` et la source avec `systemctl list-timers`.

Vérifiez `systemctl get-default` et sélectionnez `multi-user.target` via `systemctl set-default`. Avec `grubby`, indiquez le noyau donné par `grubby --default-kernel` et utilisez `--args` puis `--remove-args` pour l’argument d’exercice. L’état effectif est dans `/proc/cmdline`. Ajoutez la directive `server ADRESSE iburst` à chrony suivant la configuration locale. Après redémarrage de chronyd, lisez `chronyc sources -v` et `chronyc tracking`.

Depuis la console, ajoutez des adresses avec `nmcli con mod ex294-private +ipv4.addresses ADRESSE/PREFIXE` et `+ipv6.addresses ADRESSE/PREFIXE ipv6.method manual ipv6.never-default yes`, puis réactivez le profil. Comparez `ip -br addr`, les essais ICMP entre les deux VM et `getent hosts rhcsa-client` après ajout dans `/etc/hosts`. Pour les essais de filtrage, utilisez le service HTTP de test et vérifiez depuis `web01` avec `curl --connect-timeout 3`. Relevez règles runtime et permanentes séparément.

## H et I · Accès et sécurité

Créez le groupe et le compte avec `groupadd ex294ops` et `useradd -m -G ex294ops examops`. Configurez le secret avec `passwd examops` et la politique avec `chage -M 30 examops`. Utilisez `usermod -c 'Compte examen' examops`. Dans `visudo -f /etc/sudoers.d/70-ex294-assessment`, autorisez `%ex294ops ALL=(root) /usr/bin/id` puis vérifiez `sudo -l -U examops` et la prise d’effet sous cette identité. Les comptes témoins servent à l’exercice de suppression.

Sous `umask 027`, un fichier créé sans mode imposé prend `0640` et un dossier `0750`. Pour SSH suivez la procédure d’empreinte de [03](../../03-ssh-bootstrap/README.md). Contrôlez les types avec `ls -Z` et `ps -eZ`, et réappliquez la valeur prévue avec `restorecon`. Pour un port libre absent de la liste des labels, utilisez `semanage port -a -t http_port_t -p tcp PORT` puis `semanage port -d -p tcp PORT` après la preuve. Examinez `getsebool` avant et après le test avec `setsebool`, puis rétablissez la valeur initiale. En console isolée, `setenforce 0` permet de constater `Permissive`, suivi immédiatement de `setenforce 1` et d’un contrôle `getenforce`. Le mode normal du laboratoire reste enforcing.
