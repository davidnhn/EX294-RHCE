# Défi · 50 minutes

Préparez les systèmes de fichiers et le swap sur le disque dédié. Prouvez que les partitions, UUID et appartenances LVM des autres disques demeurent intacts. Agrandissez XFS à 3 Gio en conservant le témoin et montrez le retour après un reboot.

Vérifiez avec `ansible-playbook projects/15-storage-lvm/tests/verify.yml -e p15_disk=/dev/disk/by-id/LIEN_DU_DISQUE -e p15_data_size=3g -e p15_witness_sha256=EMPREINTE_RELEVÉE`. Rejouez sur une VM issue du snapshot du TP.
