# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le rôle est introuvable | Examiner le chemin du play et ansible-config dump | Placer le rôle sous roles/ ou définir la recherche attendue |
| Le modèle n’a pas ses paramètres | Consulter les préfixes et la précédence | Paramétrer explicitement l’invocation du rôle |
| Le fichier manque sur une base propre | Lire les messages des rôles et les dépendances | Créer le répertoire via la dépendance déclarée |
