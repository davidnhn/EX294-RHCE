# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le paquet est indisponible | Examiner repodata, architecture et DEPENDENCIES | Reconstruire le dépôt à partir des bonnes sources |
| La clé est refusée | Comparer l’empreinte complète et la signature du RPM | Utiliser la clé approuvée et conserver la vérification |
| La version ne correspond pas | Interroger la version installée et celle du dépôt | Tester depuis le snapshot initial et demander le NVR attendu |
