# Audit du parcours EX294

## Couverture

Les 25 projets contiennent chacun un cours, un TP guidé, des exercices, des incidents, un défi, une fiche, une solution et une procédure de vérification. La [matrice](../EXAM-OBJECTIVES.md) associe aux objectifs publics un exercice et une preuve d’état, y compris les stations du diagnostic EX200. Les [examens blancs](../exams/README.md) proposent cinq scénarios originaux, chacun avec préparation, barème de 300 points, correcteur par état observable, correction et restauration.

La suite statique vérifie les sources YAML, les playbooks et le lint. Elle teste aussi les erreurs intentionnelles, les inventaires, le calcul du score et la cohérence du parcours. Les [résultats exécutés](validation.md) indiquent les contextes et les commandes.

## Intégration sur VM

Avant la séance, préparez 03-ready sur les quatre VM, la résolution privée, les collections et les paquets. Prévoyez des snapshots cohérents des disques et un accès console. Depuis control, lancez le test d’intégration.

```bash
bash scripts/test-vms.sh
bash scripts/test-vms.sh --reboot
```

Le premier test vérifie la connexion et sudo, applique deux fois le projet transversal puis observe le résultat indépendant. Le second redémarre d’abord infra01, puis les web, et refait les contrôles. Exécutez la variante stockage avec un disque vierge confirmé par console et ses options explicites.

```bash
bash scripts/test-vms.sh --reboot \
  -e p24_with_storage=true -e p15_confirm=true \
  -e p15_disk=/dev/disk/by-id/LIEN_VERIFIE
```

Préservez les preuves, restaurez 03-ready sur le parc avec le disque dédié dans son état initial, puis relancez. Pour les examens, suivez le protocole de [rejeu et correction](../exams/README.md). Conservez par scénario le rapport initial, le rapport après reboot et le rapport de reconstruction.

Le contrôle RHEL 10 inclut également les voies spécifiques de préparation RPM, le rôle système, l’EE Podman et VS Code Dev Containers. Relevez les NVR, les versions dans l’image et le digest réellement utilisés. Le [journal](validation.md) indique ces tests comme en attente de l’environnement correspondant.
