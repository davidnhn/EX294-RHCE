# Développement du parcours EX294

- Écrire la documentation et les commentaires pédagogiques en français. Conserver les identifiants, mots-clés et noms techniques en anglais.
- Traiter un lot à la fois. Relier chaque exercice à une preuve d’état observable et mettre à jour la matrice et le journal de validation.
- Rendre les solutions reproductibles, utiliser les FQCN et expliquer les choix qui influencent l’idempotence. Pour une commande, expliquer la limite du module équivalent et préciser si son résultat signale un changement.
- Préserver la vérification des clés d’hôte, sudo avec validation syntaxique et SELinux enforcing pour les scénarios d’automatisation. Pour le diagnostic RHCSA, limiter l’exercice permissif à une VM isolée et revenir immédiatement à enforcing.
- Garder les clés privées, fichiers de mots de passe et secrets hors du dépôt. Fournir des exemples avec des données de laboratoire et des identifiants générés localement.
- Sur les VM, contrôler identité et périmètre avant les écritures. En stockage, exiger un identifiant stable du disque dédié, refuser les disques système et inspecter les signatures et les montages avant toute modification.
- Séparer les solutions et les validations indépendantes. Les cas volontairement invalides restent hors de la CI positive et ont une vérification d’échec dédiée.
- Distinguer les contrôles statiques, l’exécution locale et la validation sur VM. Consigner ce qui a réellement été exécuté.
