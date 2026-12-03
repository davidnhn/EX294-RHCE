# TP · Infrastructure multi-serveurs

## Prédire les dépendances avant les écritures

Depuis `03-ready`, tracez trois preuves et l’hôte qui les produit. Par exemple une requête du contrôleur vers le portail, une lecture NFS côté web et un état du timer sur infrastructure. Comparez votre ordre au résultat de `ansible-playbook projects/24-enterprise-infrastructure/solution/site.yml --list-hosts`, puis `--list-tasks`. Reconstituez quelle preuve manquerait si l’on sautait le play serveur NFS.

## Reconstruction sur les VM

Depuis la racine du dépôt sur le contrôleur, préparez un clone propre sur control, la clé de pratique et un snapshot des nœuds gérés. Travaillez avec la trame dans une branche d’exercice.

1. Partez de 03-ready. Lancez `ansible-playbook --list-hosts` puis `--list-tasks` sur le point d’entrée. Identifiez l’ordre des prérequis, de NFS serveur vers clients et de configuration avant validation.
2. Déployez tous les sous-systèmes du scénario. Lancez les contrôles depuis control puis `bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 projects/24-enterprise-infrastructure/solution/site.yml projects/24-enterprise-infrastructure/tests/verify.yml`.
3. Pour la variante stockage, ajoutez `-e p24_with_storage=true -e p15_confirm=true -e p15_disk=/dev/disk/by-id/LIEN_VERIFIE` au déploiement et au contrôle. Vérifiez le disque depuis la console avant l’exécution.
4. Redémarrez les nœuds avec l’outil du projet 00. Contrôlez infra01 et le retour de NFS, puis relancez les contrôles clients. Restaurez le snapshot et rejouez la construction dans une seconde séance.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/24-enterprise-infrastructure/solution/site.yml
ansible-playbook projects/24-enterprise-infrastructure/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
