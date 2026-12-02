# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le fichier ne se déchiffre pas | Vérifier l’identité Vault, l’en-tête et le chemin | Employer la bonne source de mot de passe |
| Les traces montrent une valeur de preuve | Vérifier les tâches de debug, les diff et les retours enregistrés | Retirer les impressions puis protéger les tâches qui traitent le secret |
| Le fichier est privé mais sa valeur est incorrecte | Comparer sous no_log l’empreinte attendue et l’empreinte réelle | Corriger la variable et rejouer le déploiement |
