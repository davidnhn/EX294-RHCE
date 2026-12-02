# Exercices autonomes

## E1 · Différencier filtrage et accès local

En console web01, retirez seulement le port de la zone privée au runtime. Comparez une requête locale et une requête depuis control. Rejouez le play.

## E2 · Réparer un mauvais contexte

Sur le fichier de ce projet, appliquez un type inadapté temporaire, observez les journaux puis corrigez avec restorecon. Gardez enforcing.

## E3 · Changer de port

Restaurez le snapshot initial, choisissez un autre port libre, vérifiez l’absence de conflit SELinux et rejouez avec la variable correspondante.

Recherche hors ligne. Recherchez `immediate`, `permanent`, `sefcontext` et `seport` avec `ansible-doc`, puis `man firewall-cmd` et `man semanage-port`.
