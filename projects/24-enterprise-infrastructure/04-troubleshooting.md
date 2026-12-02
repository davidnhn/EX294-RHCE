# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Une partie du parc converge et un client NFS échoue | Vérifier l’état d’infra01, la résolution et le pare-feu | Rétablir l’export avant de rejouer le client |
| Une seule VM possède une valeur inattendue | Comparer host_vars et le graphe | Corriger la portée et retester sur l’ensemble du groupe |
| Après un reboot le test est rouge | Comparer l’état courant et la configuration de démarrage | Déclarer la règle permanente, fstab ou enabled suivant la preuve |
