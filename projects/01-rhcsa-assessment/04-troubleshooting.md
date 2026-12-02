# Incidents RHCSA

Reproduisez les incidents sur des fichiers de laboratoire ou après snapshot. Notez le diagnostic avant de corriger. Lancez [report.sh en panne](broken-examples/report.sh) sur `services.txt`, puis faites-le évaluer avec `bash tests/check-report.sh broken-examples/report.sh ~/ex294-rhcsa/services.txt`.

| Symptôme | Observation qui permet de trancher | Correction |
| --- | --- | --- |
| Le filtre retient aussi `inactive` | `grep active` vérifie une sous-chaîne | Ancrer le champ final ou comparer le champ en shell |
| Le script répond toujours `count=0` | Le compteur est modifié dans une boucle alimentée par un pipe | Rediriger l’entrée directement vers la boucle |
| Un montage est affiché par `df` mais disparaît au reboot | La vue de `findmnt --fstab` ne donne pas l’UUID du montage | Corriger `fstab`, vérifier et refaire un boot |
| Un service est actif, mais inaccessible depuis `web01` | Comparer `ss -ltn`, le test local et la zone firewalld de l’interface privée | Corriger l’écoute ou la règle de la zone réellement utilisée |
| Les messages du boot précédent manquent | Comparer `journalctl --list-boots` et le mode de stockage | Utiliser un drop-in de stockage persistant puis retester sur deux boots |
| Changer le mode ne donne pas l’accès | Comparer `namei -l`, `ls -Z` et les AVC | Corriger le droit de traversée ou le contexte prévu selon la preuve |
