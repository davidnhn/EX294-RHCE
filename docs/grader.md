# Corriger une soumission EX294

## Préparer les deux environnements

Le correcteur utilise Python 3.12, Ansible Core et une copie de confiance du dépôt. Gardez ses rubriques, sondes, clés d’hôte et fichiers d’opérateur dans cette copie, avec un compte distinct du candidat. L’inventaire statique du correcteur doit résoudre exactement `web01`, `web02` et `infra01` dans leurs groupes. Le correcteur récupère les trois couples adresse privée/connexion SSH et construit un inventaire de collecte minimal. Les paramètres SSH non retenus sont les chemins d’identité, arguments de connexion, interpréteurs et plugins de l’inventaire d’origine. Chargez la clé autorisée dans l’agent du correcteur et préparez `~/.ssh/known_hosts` à partir des consoles. L’identité de laboratoire est vérifiée avant les sondes natives.

Le candidat rend un point d’entrée exécutable et les dépendances nécessaires, par exemple inventaire, variables, rôles, collection, données chiffrées ou fichier d’instructions selon le sujet. Le contrôleur d’exécution du candidat est une VM jetable sur le réseau privé du laboratoire. Donnez-lui uniquement les accès et ressources de séance. Examinez le périmètre et les entrées avant d’y exécuter des livrables. Conservez le correcteur, le dossier de preuves et les secrets opérateur hors de cette VM. `grade.py` exécute ses propres sondes et lit les preuves du correcteur. Les livrables sont exécutés par l’opérateur dans le laboratoire jetable.

Sur l’examen 03, préparez un fichier privé `{"lvm_disk": "/dev/disk/by-id/IDENTIFIANT_CONSIGNE"}` à partir de la réservation de l’opérateur. Sur le 04, utilisez `exam04-proof.json` produit par [la préparation Vault](../exams/exam-04/setup/create-vault.sh). Sur le 07, la [préparation Méridien](../exams/exam-07/setup/README.md) crée `operator/proof.json` avec les empreintes des hashes de comptes, l’empreinte publique, l’URL du dépôt et le lien stable. Gardez le Vault, son moyen d’ouverture et sa référence pour toute la séance. Si une preuve privée manque, les observations qui en dépendent sont bloquées.

## Collecter, redémarrer et reconstruire

1. **Sceller la soumission.** Conservez une copie privée et immuable des livrables, par exemple une archive créée et vérifiée par l’opérateur. Calculez son SHA-256, puis ouvrez la séance avec `--open-session` et la preuve opérateur éventuelle. Gardez cette séance et ses références ensemble. Vérifiez le snapshot de départ, les trois alias et les marqueurs. Pour le sujet 05, le point de départ est `exam05-broken` ou `03-ready` avec le seed opérateur rejoué.
2. **Relever l’état remis.** Depuis la copie de confiance, collectez la phase `initial` quand le candidat a rendu son travail. Elle mesure l’état des trois VM et leur `boot_id`. Un état initial conforme est une première preuve.
3. **Vérifier la convergence.** Sur le contrôleur jetable, exécutez une deuxième fois le même point d’entrée complet contre le même parc avec ses entrées scellées. Utilisez `ANSIBLE_NOCOLOR=1` et le callback stdout standard pour enregistrer le récapitulatif privé. Contrôlez les trois cibles, le code de sortie, l’absence de sélection par tags, limite, `--check` ou tâche de départ et `changed=0`. Vérifiez que les tâches attendues ont réellement joué. Le correcteur peut lire le journal avec `--convergence-log`. Le récapitulatif seul ne prouve pas qu’une condition `when` a exercé la branche attendue.
4. **Redémarrer avec accord.** Après confirmation du parc et du créneau, l’opérateur peut lancer le [playbook dédié](../projects/00-lab-environment/tests/reboot-managed.yml) avec `-e lab_reboot_confirm=true` et son inventaire approuvé. Collectez la phase `reboot` à la reconnexion, avant toute réparation. Le correcteur compare le `boot_id` sur chacun des trois nœuds.
5. **Préserver et restaurer.** Copiez les premières observations, le relevé privé et les livrables hors du système restauré. L’opérateur confirme explicitement le snapshot et chaque disque visé avant restauration. Le correcteur ne pilote aucune restauration. Reprenez le point initial de chaque sujet et contrôlez l’absence de l’état demandé ou la présence des dérives du seed.
6. **Reconstruire.** Depuis le contrôleur jetable propre, exécutez uniquement les livrables scellés avec les entrées opérateur prévues. Relevez cibles, retour et cause d’échec éventuel. Collectez la phase `rebuild` même si une tâche candidate a échoué et que les VM restent joignables. L’opérateur atteste que la base et la soumission ont été vérifiées. Le correcteur compare les sondes initialement réussies aux sondes du parc reconstruit.
7. **Publier le résultat.** Reprenez les trois fichiers d’observations et le relevé opérateur liés à la même soumission. En cas d’interruption de collecte, recommencez dans un dossier de preuves neuf avec les mêmes entrées et préservez les captures antérieures.

Exemple pour le sujet 02, depuis la copie du correcteur. Le dossier parent existe et l’archive scellée appartient à l’opérateur. Les trois commandes de collecte s’intercalent entre les opérations décrites ci-dessus.

```bash
set -euo pipefail
proof_dir=$(mktemp -d)
submission=$(sha256sum /chemin/prive/soumission.tar.gz | cut -d ' ' -f 1)
inventory=inventories/lab/hosts.yml
session="$proof_dir/session.json"
python3 exams/grade.py 02 --submission "$submission" --open-session "$session"

python3 exams/grade.py 02 --inventory "$inventory" --submission "$submission" --session "$session" \
    --phase initial --record "$proof_dir/initial.json" || test "$?" = 2

# Exécuter le second passage dans le laboratoire, puis redémarrer avec accord.
python3 exams/grade.py 02 --inventory "$inventory" --submission "$submission" --session "$session" \
    --phase reboot --record "$proof_dir/reboot.json" || test "$?" = 2

# Après sauvegarde, restauration explicitement confirmée et reconstruction.
python3 exams/grade.py 02 --inventory "$inventory" --submission "$submission" --session "$session" \
    --phase rebuild --record "$proof_dir/rebuild.json" || test "$?" = 2

python3 exams/grade.py 02 --submission "$submission" --session "$session" --evaluate "$proof_dir" \
    --review "$proof_dir/review.json" --convergence-log "$proof_dir/rejeu.log" \
    --execution-rc "$replay_rc" --record-convergence "$proof_dir/convergence.json" \
    --mode correction --report "$proof_dir/rapport.json"
```

Ajoutez `--proof /chemin/prive/preuve.json` à l’ouverture et à chacune des trois collectes pour les sujets 03, 04 et 07. `replay_rc` contient le code retour réellement relevé par l’opérateur avant les autres commandes, par exemple `rc=0; ansible-playbook ... >rejeu.log 2>&1 || rc=$?` dans le contrôleur jetable. Les fichiers de destination doivent être neufs. Un code 2 lors d’une collecte individuelle est attendu tant que l’évaluation est en cours. Vérifiez la présence du fichier et le champ `process` avant de passer à la phase suivante.

Le reçu de convergence retient le code annoncé par l’opérateur et les compteurs par alias extraits du dernier récapitulatif. Utilisez `--convergence-receipt` pour réévaluer ce reçu. L’opérateur atteste que le journal vient d’une exécution complète de la soumission scellée, sur les bonnes cibles, sans sélection partielle. La séance lie les preuves privées à la collecte sans les publier. Les observations ou revues antérieures à ce format doivent être reprises.

### Décrire les preuves de livrables

Le fichier `review.json` est produit par l’opérateur. Il contient `schema: 2`, l’`exam` sous forme de chaîne, le `submission_sha256`, le `session_id` repris dans le fichier de séance et un objet `checks`. Remplacez les valeurs de démonstration par celles de la séance.

```json
{
  "schema": 2,
  "exam": "02",
  "session_id": "d0bff6bd-d534-410c-80b9-a9aa69c19cd5",
  "submission_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
  "checks": {
    "backup-trigger": "PASS",
    "reconstruction": "PASS"
  }
}
```

| Portée | Clé et preuve à examiner |
| --- | --- |
| Tous | `convergence` par revue ou `--convergence-log`. `reconstruction` après validation de la base propre et du rejeu scellé. Une erreur de playbook connue donne `FAIL`. Un environnement ou un journal indisponible donne `BLOCKED`. |
| 01 | `inventory` via l’inventaire livré, ses groupes et un accès effectif au laboratoire. `group-catalog` via inspection du flux de données et un rejeu sur une variante de groupe isolée. `navigator` via une exécution réelle sur ce runtime. `rpm-source` via le dépôt approuvé, son URL ou chemin, le contrôle GPG et la trace DNF de la provenance de `tree`. |
| 02 et 05 | `backup-trigger` via le service lié, le dernier déclenchement du timer et une archive à jour sur une copie d’exercice jetable. Si cron pourrait expliquer le même résultat, suivez le journal de l’unité et relevez le contenu sur une fixture fraîche. |
| 03 et 04 | `role-reuse` via l’invocation du rôle livré et le résultat produit sur la base de départ. Le rôle peut être organisé librement et testé avec une seconde valeur. |
| 04 | `collection-use` via installation propre du tarball fourni, résolution du FQCN et exécution. `vault-use` via utilisation réelle de l’entrée chiffrée, puis observation du résultat. `vault-traces` via exécution avec `--diff` et recherche privée de la valeur synthétique dans les sorties. Conservez seulement le verdict sur la fuite dans le rapport. |
| 05 | `http-origin` via le document effectivement servi sous `/srv/ex294-14`, confirmé par la configuration chargée et, si nécessaire, une variante du fichier sur clone jetable. `sudo-group` via le groupe d’exercice et la politique résolue. `diagnosis` via les symptômes, observations, causes et réparations des écarts. |
| 06 · contrôleur | `git-clone`, `git-branch` et `git-index` via le bare, l’origine du commit de départ, la branche et le diff indexé. `core-config` et `navigator-config` via les réglages effectifs. `configuration-diagnosis` via la divergence reproduite dans une copie et son explication. `inventory` via les groupes et adresses effectivement utilisés. |
| 06 · accès et éditeur | `ssh-trust` et `ssh-key` via la référence console, l’essai de refus et la connexion de la nouvelle clé. `ansible-access` via les trois cibles et l’UID effectif. `navigator-doc`, `navigator-run` et `collection-use` via la recherche, l’artefact et l’installation observés. `vscode-nav`, `vscode-push` et `vscode-container` nécessitent les opérations observées dans VS Code. `second-clone` compare le SHA récupéré, les dépendances résolues et le résultat reconstruit. |
| 07 | `registered-result`, `templated-render` et `profile-map` vérifient la dérivation sur une variante de données. `rpm-source` vérifie le dépôt et sa clé, `membership-preserved` et `ssh-key` comparent les accès préexistants, `vault-use` et `vault-traces` vérifient le Vault et le diff. `handlers-replay` compare modification et rejeu. `storage-exclusions` compare en privé les relevés des disques exclus. `role-reuse` observe deux profils du rôle. |
| 08 | `configuration-diagnosis`, `control-types`, `publication-condition` et `task-reuse` s’exercent avec la copie dégradée et une variante de publication. `registered-result`, `reader-status` et `dynamic-recovery` comparent le lecteur réussi, le code 42 et une panne inattendue. `handlers-replay` observe le rechargement. `http-origin` identifie la racine servie, `system-role-use` vérifie le README du RPM et l’invocation sur RHEL, `installed-role` atteste l’installation hors ligne. `diagnosis` associe les mesures et leurs causes. `bash-receipt` vérifie les cas succès, absent et périmé. |

Confirmez l’absence d’un livrable exigé par `FAIL` lorsque la revue a bien eu lieu. Omettez la clé ou utilisez `NOT_ASSESSED` lorsque la revue est en attente. Évaluez les effets et l’origine des données. Plusieurs modules, variantes d’inventaire et organisations Ansible peuvent produire une preuve valide. Un mot-clé trouvé dans les sources ne démontre ni l’invocation ni la reconstruction.

Les contrôles HTTP en réseau sont effectués depuis le pair privé et complètent l’inspection de la zone. Quand l’opérateur dispose d’un trajet isolé explicitement interdit par le scénario, confirmez aussi le refus depuis ce trajet. Vérifiez d’abord que le réseau et l’hôte existent. En l’absence de trajet distinct, le rapport prouve les règles, leur persistance et la réponse depuis le pair autorisé. Les contrôles sudo utilisent une commande positive attendue et l’interrogation d’autorisation d’une commande distincte sans l’exécuter.

## Interpréter le rapport

| Verdict | Signification |
| --- | --- |
| `PASS` | Toutes les observations nécessaires au sous-critère réussissent. |
| `FAIL` | Une observation exploitable diverge ou un livrable exigé est absent après examen. |
| `BLOCKED` | Transport, délai, outil du correcteur indisponible ou prérequis opérateur empêche un verdict. L’absence d’un outil fourni par un paquet explicitement à installer dans le sujet est un écart candidat. |
| `NOT_ASSESSED` | Phase ou examen de preuve en attente, ou sous-critère conditionné par un prérequis déjà évalué en échec. |

Le rapport de correction indique les points acquis par sous-critère, les sondes qui les justifient et les objectifs à réviser. Un sous-critère à plusieurs sondes est crédité une seule fois. Un état du témoin situé sur un volume non prouvé apparaît en `NOT_ASSESSED` par dépendance et aucun point de conservation n’est attribué. Un manque de données laisse `score: null`. Les champs `confirmed_points` et `assessed_points` donnent la progression de la correction. Parmi les verdicts de phase, `PASS` certifie la collecte de cette phase. Le verdict des sous-critères précise ensuite ce qui a persisté.

Le code 0 correspond à 300 points sur un résultat complet, le code 1 à un résultat complet inférieur à 300, et le code 2 à une correction incomplète ou à une entrée refusée. Le barème sur 300 points sert à l’entraînement. Les règles officielles de notation demeurent celles de Red Hat.

Les preuves enregistrées identifient la soumission, le barème, le périmètre de collecte et la phase. Les sorties brutes restent temporaires sur le correcteur et les rapports contiennent des verdicts. Gardez les journaux de rejeu dans le dossier privé. Un relevé opérateur provenant d’une source de confiance est indispensable pour attester les interventions de snapshot et l’usage des livrables. [Audit par sujet](grader-audit.md) · [Journal de validation](validation.md)
