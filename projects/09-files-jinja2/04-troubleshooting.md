# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Une ligne apparaît à chaque passage | Examiner si regexp correspond aussi à l’état après modification | Ancrer sur la clé commune |
| Un bloc existe en double | Comparer la valeur de marker et les limites visibles | Conserver un marqueur unique avec le jeton {mark} |
| Les collectes s’écrasent | Lire le chemin produit pour les différents hôtes | Conserver flat désactivé sur une destination commune |
