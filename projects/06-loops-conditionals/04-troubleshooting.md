# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| `loop` rejette un dictionnaire | Lire le type avec `type_debug` | Utiliser `dict2items` pour fabriquer la liste |
| `frontend` existe sur infra01 | Lire `group_names` et rechercher un fichier ancien | Corriger la condition et converger vers l’absence sur infra01 |
| Le réessai donne un échec stable | Afficher le chemin et la valeur de `stat.exists` | Faire dépendre le test d’une condition qui peut réellement devenir vraie |
