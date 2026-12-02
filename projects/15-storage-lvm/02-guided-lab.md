# TP · Stockage, LVM et persistance

Depuis la racine du dépôt sur le contrôleur, préparez le lien stable du disque dédié, son relevé de console et un snapshot de retour. Travaillez avec la trame dans une branche d’exercice.

1. Sur la console, recoupez `lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,SERIAL`, `findmnt -no SOURCE /`, le port SATA et `ls -l /dev/disk/by-id`. Examinez `wipefs --no-act` et les PV présents. Gardez une copie du relevé. Remplacez `LIEN_DU_DISQUE` par le lien vérifié.
2. Enchaînez partition GPT, PV/VG et trois LV avec des tailles absolues. Appliquez XFS et ext4, montez-les avec entrées persistantes et activez seulement le swap de ce scénario.
3. Écrivez un témoin sous `/srv/ex294-data`, relevez son checksum et `df -B1`. Rejouez avec `-e p15_data_size=3g`, puis comparez le fichier, le volume, le FS et les montages après reboot.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/15-storage-lvm/solution/site.yml -e p15_confirm=true -e p15_disk=/dev/disk/by-id/LIEN_DU_DISQUE
ansible-playbook projects/15-storage-lvm/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
