# TP · Stockage, LVM et persistance

## Tester les entrées avant de toucher au disque

Sous WSL, lancez `python3 projects/15-storage-lvm/tests/check-preflight.py` dans le venv du parcours. Prédisez le traitement de `2g` et `2gb` avant de lire les assertions. Les autres cas portent sur les données simulées du script `inspect_disk.py`. Sur la VM, tracez le disque réservé jusqu’au montage avec le protocole ci-dessous et gardez le relevé de référence.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez le lien stable du disque dédié, son relevé de console et un snapshot de retour. Travaillez avec la trame dans une branche d’exercice.

1. Sur la console, recoupez `lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,SERIAL`, `findmnt -no SOURCE /`, le port SATA et `ls -l /dev/disk/by-id`. Examinez `wipefs --no-act` et les PV présents. Gardez une copie du relevé. Remplacez `LIEN_DU_DISQUE` par le lien vérifié.
2. Enchaînez partition GPT, PV/VG et trois LV avec des tailles absolues. Appliquez XFS et ext4, montez-les avec entrées persistantes et activez seulement le swap de ce scénario.
3. Créez `/srv/ex294-data/extension-witness.txt` après avoir vérifié que le montage est actif. Relevez son SHA-256. Rejouez avec `-e p15_data_size=3g` et présentez le relevé initial au vérificateur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
storage=projects/15-storage-lvm
disk=/dev/disk/by-id/LIEN_DU_DISQUE
ansible-playbook "$storage/solution/site.yml" -e p15_confirm=true -e "p15_disk=$disk"
ansible-playbook "$storage/tests/verify.yml" -e "p15_disk=$disk"
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.

## Extension et contrôles négatifs

Sur un snapshot où le disque est vierge ou le LV de données est à 2 Gio, lancez le test [extension.yml](tests/extension.yml). Il valide le montage de départ avant la création du témoin, relève son SHA-256, augmente le LV à 3 Gio, agrandit XFS et compare les octets du témoin. Exécutez ce scénario une fois par restauration du snapshot. Après redémarrage, utilisez le vérificateur avec `-e p15_data_size=3g` et `-e p15_witness_sha256=EMPREINTE_RELEVÉE`.

```bash
ansible-playbook "$storage/tests/extension.yml" -e p15_confirm=true -e "p15_disk=$disk"
```

Le calcul de capacité additionne les deltas de tous les LV et les convertit en extents. Il laisse les LV existants en place si l’ensemble du plan manque d’espace.

| État de départ | Commande supplémentaire | Résultat attendu |
| --- | --- | --- |
| Snapshot vierge sans VG | Ajouter `-e p15_lv_only=true` au déploiement | `VG absent`. Le mode LV seul ne partitionne ni ne crée le VG. |
| VG préparé sur le disque dédié de 8 Gio | Ajouter `-e p15_lv_only=true -e p15_data_size=8g` | `Espace insuffisant`. Les LV et le témoin restent intacts. |

Le déploiement compare, même en cas d’échec, la géométrie des partitions, les signatures visibles par lsblk, les UUID et les appartenances PV/VG sur les autres disques. Cette preuve concerne les métadonnées relevées. Les paquets, fstab et la réservation sont écrits sur le système de la VM dans le cadre du TP.
