# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le nom ne se résout pas | Comparer getent et /etc/hosts du client | Déclarer le nom exactement comme dans fstab et la carte |
| Le montage échoue par accès refusé | Examiner exportfs -v et l’IP source du trajet | Autoriser les bons clients et préserver root_squash |
| Le montage automatique n’apparaît pas | Lire journalctl -u autofs et accéder à la clé avant findmnt | Corriger la carte et son inclusion dans auto.master |
