# Infrastructure multi-serveurs

**Prérequis** — snapshot `03-ready` et maîtrise des projets 12, 14 à 19 du scénario.

**Objectifs** — assembler un déploiement, expliquer son ordre et prouver reconstruction, convergence et persistance sur l’ensemble attendu.

- **HIGH** — rejeu complet sur base fraîche et contrôles multi-hôtes.
- **MEDIUM** — isolation d’une dérive et dépendances entre sous-systèmes.
- **LOW** — variante de stockage réservée.

## Distinguer trois preuves d’une même livraison

1. **Reconstruction**. Partez du snapshot convenu et démontrez d’abord qu’une preuve applicative manque. Le point d’entrée rend ensuite l’ordre explicite par `import_playbook`. Le NFS construit son serveur avant de configurer les clients.
2. **Convergence**. Rejouez avec les mêmes variables et cibles. Le script exige la couverture de `web01,web02,infra01`. Un détail `skipped` peut être normal. L’absence de la tâche qui prouve un état, un échec récupéré ou un sous-ensemble joué demandent une investigation.
3. **Persistance**. Confirmez le changement d’identifiant de boot et relisez HTTP, NFS, attributs et services. Une configuration écrite et un service actif avant reboot ne démontrent pas ce passage.

Le contrôleur assemble les plays et rend les variables. Les cibles web et infrastructure portent des états distincts et les vérifications traversent le réseau. Dans la variante, `p24_with_storage | default(false) | bool` part d’une valeur éventuellement absente. `default(false)` la remplace puis `bool` normalise la décision. Le play de stockage conserve ses propres gardes, sa confirmation et son disque identifié.

Un point d’entrée assemble des sous-systèmes reproductibles. Les cibles web et infrastructure ont des responsabilités distinctes. Les imports rendent l’ordre visible. Les rôles paramétrés conservent les différences du parc. Les contrôles traversent les couches de Linux et observent les interfaces consommées par les autres nœuds.

Un test de reconstruction compare deux situations. Avant le déploiement, les preuves propres à l’entreprise échouent sur une base propre. Après rejeu, les services, accès et montages sont observables. Vérifiez la persistance avant de conclure.

[Consignes publiques EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux)
