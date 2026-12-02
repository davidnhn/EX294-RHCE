# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le garde refuse un disque déjà utilisé | Examiner les montages, signatures et rapport pvs depuis la console | Reprendre un disque vierge dédié et conserver les données existantes |
| Le VG existe sur un autre PV | Lire pvs et le rôle du marqueur de réservation | Rétablir le snapshot ou choisir un scénario distinct avec un autre VG |
| Le LV grandit, XFS conserve sa taille | Comparer lvs, findmnt et df | Agrandir le FS monté puis vérifier l’empreinte du témoin |
