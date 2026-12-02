# Fiche · NFS, réseau et autofs

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les exports effectifs | `exportfs -v` |
| Tester résolution et route | `getent ahostsv4 nfs.ex294.test ; ip route get ADRESSE` |
| Observer fstab et état réel | `findmnt --fstab ; findmnt` |
| Lire les logs autofs | `journalctl -u autofs` |
