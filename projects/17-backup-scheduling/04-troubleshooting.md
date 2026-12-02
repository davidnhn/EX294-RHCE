# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Un job fonctionne en terminal mais échoue en cron | Lire le journal et les chemins utilisés | Fournir des chemins absolus et une sortie utile |
| L’archive change à chaque passage | Examiner l’heure du conteneur gzip et les métadonnées tar | Fixer les métadonnées nécessaires au contenu déterministe |
| Le timer reste sans prochaine exécution | Lire list-timers et la syntaxe du calendrier | Corriger l’unité timer puis recharger systemd |
