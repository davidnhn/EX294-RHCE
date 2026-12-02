# Incidents

La [fixture défectueuse](broken-examples/header.conf) sert à reproduire le premier incident.

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le candidat échoue au contrôle | Lancer httpd -t avec Include sur la fixture | Corriger la directive avant le remplacement |
| Le fichier change et l’en-tête reste ancien | Consulter les notifications, l’ordre des tâches et le journal | Aligner notify et listen, puis positionner le flush avant lecture |
| Le service est rechargé à chaque passage | Examiner le contenu rendu et la tâche qui notifie | Retirer les valeurs variables à chaque exécution |
