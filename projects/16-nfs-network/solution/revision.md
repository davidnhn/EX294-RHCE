# Correction et révision

## Construction S

Utilisez le garde dans chaque play. Sur `infra01`, enregistrez `exportfs -v` avec `changed_when: false` et passez sa sortie à la logique de vérification des [exports réels](../tests/files/verify_exports.py). Sur le groupe web, appliquez les lectures du [vérificateur](../tests/verify.yml) à `findmnt`, au catalogue et à `systemctl is-active/is-enabled autofs`. Ne réutilisez pas la valeur client `ro` pour conclure sur l’export. La fixture serveur `rw` doit être rejetée même avec clients `ro`.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le client restreint ses propres opérations. D’autres montages autorisés peuvent demander rw.
2. Il déclenche le montage à la demande et permet ensuite d’en observer la source.
3. Une chaîne d’adresse tirée des variables d’un hôte.
4. Le montage dépend de la disponibilité du réseau.
5. Autofs activé et, après le redémarrage prévu, lecture des deux chemins et vérification des montages.

[Revenir à la fiche](../06-cheatsheet.md)
