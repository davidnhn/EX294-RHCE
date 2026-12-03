# Stockage, LVM et persistance

Une partition donne un périphérique au PV. Le VG agrège de l’espace et le LV en prélève une taille. Le montage et le type de FS sont vérifiables indépendamment. `parted`, `lvg`, `lvol`, `filesystem` et `mount` couvrent des couches distinctes.

La garde refuse un disque monté, une taille inattendue, un lien non stable, une signature hors scénario ou un VG déjà présent ailleurs. La première exécution exige un disque vierge, puis réserve son identité dans `/etc/ex294-storage-id`. Les reprises acceptent seulement le chemin et la structure attendus. Un agrandissement XFS doit laisser intact le contenu. La taille absolue et `shrink: false` évitent la réduction et les extensions répétées.

Une nouvelle réservation enregistre l’alias by-id, la capacité et, si lsblk les fournit, le WWN et le numéro de série. Un chemin noyau comme `/dev/sdb` peut changer au redémarrage. Si un identifiant enregistré change ou disparaît, vérifiez l’attachement et le disque en console. Une ancienne réservation texte conserve les contrôles du lot 1. Une restauration cohérente au snapshot vierge permet de créer une réservation enrichie.

[Systèmes de fichiers RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/) · [Module filesystem](https://docs.ansible.com/projects/ansible/13/collections/community/general/filesystem_module.html)
