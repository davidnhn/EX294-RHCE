# Incidents d’amorçage

| Symptôme | Observation | Correction |
| --- | --- | --- |
| `Permission denied (publickey)` | `ssh -vv` montre les clés proposées. `namei -l` montre les permissions du chemin | Charger la bonne clé et corriger propriétaire ou modes sur la console |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | L’empreinte diffère de `known_hosts` | Vérifier le changement depuis la console puis mettre à jour l’entrée confirmée |
| `Missing sudo password` | Vérifier le compte effectif et `sudo -l` | Demander le mot de passe opérateur ou vérifier la règle du compte de laboratoire |
| Python introuvable | Comparer `raw` et `ping` | Corriger `ansible_python_interpreter` ou installer Python par le processus de préparation |
| Fichier sudoers rejeté | Tester `visudo -cf broken-examples/sudoers.txt` sur un exemplaire local | Corriger la parenthèse et garder la validation dans la tâche |
| Écriture bloquée malgré les modes | Consulter `ls -Z` et les AVC récents sur la VM | Comparer le contexte à la politique avec `matchpathcon` et rétablir avec `restorecon` |
