# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| L’alias ne suit pas le hostname | Comparer inventaire et hostnamectl | Gardez l’alias pour la connexion et contrôlez le hostname comme état séparé |
| Chronyd est actif sans source sélectionnée | Lire chronyc sources et le trajet UDP vers la source | Corriger ou fournir une source joignable avant d’exiger la synchronisation |
| Le noyau a la bonne valeur jusqu’au reboot | Lire les fichiers sysctl.d et leur ordre | Fixer la valeur persistante et éliminer la configuration contradictoire du TP |
