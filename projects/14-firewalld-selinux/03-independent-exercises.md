# Exercices autonomes

[Déploiement D · Publier un service et prouver le refus sur l’autre nœud](07-deployment.md)

## S · Écrire un contrôle de l’ouverture et du contexte

Construisez un play d’observation pour la VM web du TP. Démontrez que le port est autorisé en runtime et au boot, que SELinux est enforcing et que le fichier a le contexte attendu. Ajoutez la lecture depuis le contrôleur et exigez `changed=0` pour le play d’observation.

1. Conservez des résultats distincts pour le pare-feu, SELinux et la requête.
2. Choisissez le contexte et la zone du TP, puis mesurez leurs états réellement chargés.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Différencier filtrage et accès local

En console web01, retirez seulement le port de la zone privée au runtime. Comparez une requête locale et une requête depuis control. Rejouez le play.

## E2 · Réparer un mauvais contexte

Sur le fichier de ce projet, appliquez un type inadapté temporaire, observez les journaux puis corrigez avec restorecon. Gardez enforcing.

## E3 · Changer de port

Restaurez le snapshot initial, choisissez un autre port libre, vérifiez l’absence de conflit SELinux et rejouez avec la variable correspondante.

Recherche hors ligne. Recherchez `immediate`, `permanent`, `sefcontext` et `seport` avec `ansible-doc`, puis `man firewall-cmd` et `man semanage-port`.
