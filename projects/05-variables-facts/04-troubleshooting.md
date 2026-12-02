# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le rapport contient un dictionnaire à la place du noyau | Inspecter `p05_kernel.stdout` et `stdout_lines` | Choisir précisément le champ du résultat |
| Un fact d’un autre hôte manque | Distinguer les facts collectés et les variables d’inventaire | Collecter sur cet hôte ou lire la valeur d’inventaire prévue |
| Une surcharge est ignorée | Afficher la valeur effective et son type dans le play | Utiliser une extra-var JSON ou corriger la portée |
