# Incidents

La [fixture défectueuse](broken-examples/bad.json) sert à reproduire le premier incident.

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le parseur refuse le JSON candidat | Lire le fichier de fixture avec json.tool | Corriger la syntaxe ou déclencher la reprise explicite |
| Un incident inattendu aboutit à rescued | Lire la condition du secours et `ansible_failed_task` | Renvoyer l’échec avec `fail` si le cas sort de la reprise prévue |
| Une lecture affiche changed | Examiner la commande et son code de retour | Définir `changed_when: false` pour une lecture |
