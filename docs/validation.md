# Validation

## Niveaux de preuve

| Niveau | Contrôle | Preuve |
| --- | --- | --- |
| Statique | YAML, syntaxe Ansible, lint, scripts shell | Commandes de CI avec code de sortie |
| Local | Inventaire, configuration, découverte de modules et cas d’échec | Assertions sur les groupes et sorties réelles |
| VM | Déploiement puis contrôle indépendant | SSH, identité, RPM, systemd et HTTP |
| Idempotence | Exécuter le playbook deux fois, en mode normal | `changed=0` au second passage, état contrôlé |
| Persistance | Redémarrer les cibles une par une | Nouvel ID de boot et mêmes contrôles fonctionnels |
| Reconstruction | Restaurer le snapshot antérieur au déploiement | Échec attendu du test avant, réussite après rejeu |

`--check` simule les modules compatibles. Un nouveau paquet peut rester indisponible pour les tâches suivantes en simulation. `--syntax-check` vérifie le chargement du playbook. Une vérification sur VM utilise les commandes et protocoles propres au service. Les changements initiaux peuvent varier suivant le snapshot.

## Journal

| Date | Périmètre | Exécution |
| --- | --- | --- |
| 2026-12-02 | Lot 0 | Sources officielles EX294, EX200, AU294, RHCE et compatibilité documentaire examinées |
| 2026-12-02 | Lot 0 | Résolution des versions épinglées sous Ubuntu WSL, Python 3.12.3. Installation des outils et `pip check` réussis |
