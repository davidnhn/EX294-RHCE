# Audit correctif EX294

## Lot 8 · Vues de contrôle et infrastructure autonome

Les sondes de contenu d’Aurore et du témoin de Méridien utilisent l’élévation attendue pour les fichiers protégés. La fixture WSL exerce les commandes réelles des rubriques avec root et nobody. Les critères de review des trois sujets ont une fiche d’autoévaluation. Les [constats sur les huit rubriques](grader-audit.md) documentent la portée de cette revue.

Le [parc autonome](../projects/24-enterprise-infrastructure/solution/enterprise/README.md) isole ses sources et vérifie l’état sans charger les rôles de déploiement. L’export exclut le dépôt parent, les sujets et les entrées privées. Le [protocole du lot 9](../projects/24-enterprise-infrastructure/solution/enterprise/validation.md) exige les transactions signées, les contrôles RHEL, la persistance et la reconstruction sur VM. Consulter le [journal](validation.md) pour les résultats effectivement observés.

Base auditée `5d8f8e1734409993c9b511a2cc1fd85e4f3fd822`. Branche `improvement/rhce-training-v2`. Revue réalisée le 3 décembre 2026.

**Haute** signale un succès trompeur, un état persistant non couvert ou un scénario de stockage insuffisamment protégé. **Moyenne** signale une preuve partielle ou un prérequis manquant. **Faible** désigne un contrôle cohérent dont la portée mérite d’être précisée. La sévérité porte sur le parcours pédagogique.

## Comparaison des 25 projets

Les chemins de la dernière colonne sont relatifs à `projects/<projet>`. Les énoncés, starters et solutions restent les points de référence pour relire les attentes. Une preuve manuelle exige de conserver la sortie de commande et le contexte d’exécution.

| Projet | Sévérité | Écart ou limite constatés | Correction et preuve attendue |
| --- | --- | --- | --- |
| 00 · Laboratoire | Moyenne | Le script vérifie l’identité Linux, SSH, Python et les bindings. Le réseau privé, les disques VirtualBox et le snapshot ne sont pas prouvés automatiquement. | `tests/check-node.sh` contrôle les prérequis. Compléter par `ip route get` depuis control, le relevé SATA/by-id en console et le test de restauration du défi. |
| 01 · RHCSA | Haute | Le correcteur automatique couvre un sous-ensemble des stations A, C, D, E, F, H et I. Un succès ne valide pas les transactions RPM/Flatpak, NFS, réseau ou la récupération de démarrage. | Les preuves par station restent exigées avec `03-independent-exercises.md` et `tests/check-state.sh`. Le rapport de shell a une preuve locale. Les stations B à I nécessitent leurs travaux pratiques et relevés. |
| 02 · Inventaires | Faible | La parité INI/YAML et le pattern sont testés. L’exercice de modification de configuration et la publication Git depuis VS Code sont manuels. | Utiliser `tests/check-inventory.sh`, `ansible-config dump --only-changed` et un second clone du dépôt bare pour le défi. |
| 03 · SSH | Haute | Le vérificateur acceptait tout fichier de clés au bon mode si la connexion pouvait déjà fonctionner autrement. | `tests/verify.yml` compare le fichier distant à la clé publique attendue et vérifie type, groupe, propriétaire et mode. La vérification SSH initiale de l’empreinte reste une étape opérateur. |
| 04 · YAML | Haute | Le contrôle HTTP et systemd est indépendant. Le script partagé pouvait accepter uniquement les hôtes qui apparaissaient dans son récapitulatif. | Le contrôle de convergence compare sélection et récapitulatifs. Le défi conserve la preuve de rétablissement après dérive et après reboot. |
| 05 · Variables | Moyenne | Le JSON, le noyau et la valeur d’inventaire sont vérifiés. La précédence et le type des variantes se démontrent avec exécutions comparées. | `tests/verify.yml` reçoit la même extra-var que la solution. Noter les valeurs effectives avec et sans extra-var pour E1. |
| 06 · Boucles | Moyenne | Des fichiers aux bons noms mais vides passaient. L’échec de retry demeure une exécution distincte. | `tests/verify.yml` lit maintenant les marqueurs. Pour E3, fournir le chemin absent, relever l’épuisement des tentatives et rejouer avec le chemin normal. |
| 07 · Reprise | Moyenne | Le JSON final démontre le profil, sans prouver seul l’exécution du secours ou la visibilité d’une panne étrangère. | Utiliser `tests/verify.yml` avec p07_simulate_invalid et conserver le récapitulatif rescued. Vérifier un retour non nul pour l’entrée non prévue du TP. Le scénario de secours est volontairement exclu du verdict de convergence normale. |
| 08 · Handlers | Moyenne | L’en-tête HTTP est observé, mais un en-tête déjà présent ne démontre ni une notification ni l’absence de rechargement au second passage. | Associer `tests/verify.yml` aux récapitulatifs et comparer le service effectif avant et après le candidat invalide. Projet 04 requis. |
| 09 · Fichiers | Haute | Un artefact périmé pouvait satisfaire le test. Le catalogue et les blocs en double étaient insuffisamment vérifiés. | `tests/verify.yml` compare les SHA-256, valide chaque entrée inventoriée, le rôle et les marqueurs du bloc. La conservation de lignes opérateur ajoutées se prouve sur la variante E1. |
| 10 · Réutilisation | Moyenne | Un chemin web vide ou un répertoire pouvait passer. La variante désactivée sur base propre n’était pas vérifiable par le même test. | `tests/verify.yml` lit le marqueur et accepte p10_enable_web=false sur base propre. Garder la preuve séparée de sélection via tags et limite. |
| 11 · Paquets | Haute | Le format du INI importait davantage que le sens des clés. RPM seul ne prouve pas l’origine d’une transaction. | `tests/verify.yml` analyse réellement la section et valide baseurl, clé, activation, GPG et version demandée. Utiliser un snapshot sans paquet, vérifier l’empreinte et conserver la transaction DNF du TP. |
| 12 · Comptes | Moyenne | UID, groupe, clé et sudo id sont testés. L’héritage réel du groupe, la portée des autres droits et la rotation du mot de passe restent des preuves d’exercice. | Garder les essais E1–E3 de `03-independent-exercises.md`. La clé publique du projet 03 est requise et la variante mot de passe utilise le projet 21. |
| 13 · Web | Haute | Un Apache actif mais désactivé au boot passait si l’unité de contrôle était activée. | `tests/verify.yml` exige l’activation des deux unités et compare le vhost réellement servi. |
| 14 · SELinux | Haute | Le contexte pouvait correspondre à une politique erronée. La valeur de connexion utilisée dans une délégation devait être résolue sur l’hôte web. | `tests/verify.yml` compare le type SELinux réel et emploie explicitement hostvars pour la requête privée. La zone doit être celle de l’interface privée. |
| 15 · LVM | Haute | Un LV de mauvaise taille, un montage d’une autre source et une croissance incomplète du FS pouvaient passer. | `tests/verify.yml` vérifie PV, VG, tailles, supports, montages, fstab et swap. `tests/extension.yml` compare le témoin après croissance. `solution/site.yml` vérifie les extents et compare les métadonnées des autres disques avant/après. |
| 16 · NFS | Haute | Un deuxième montage de type NFS provenant d’un autre export pouvait passer. fstab était vérifié par préfixe. | `tests/verify.yml` vérifie la source exacte et ro pour les deux montages et fstab, puis contrôle nfs-server et l’export côté serveur. Vérifier après remise en marche de l’infrastructure. |
| 17 · Sauvegarde | Haute | Une commande cron commentée et une archive aux fins de lignes différentes pouvaient être validées. crond actif ne prouvait pas son activation. | `tests/verify.yml` compare la ligne exécutable et les données restaurées avec leurs retours ligne, puis l’activation de crond et du timer. La preuve d’un déclenchement reste le journal timer/cron du TP. |
| 18 · Socle | Haute | Le réglage noyau courant pouvait masquer une déclaration persistante absente. La référence était vérifiée par mode seulement. | `tests/verify.yml` vérifie la déclaration sysctl, applique les contrôles d’identité sur le document et compare son contenu. La synchronisation réelle dépend d’une source NTP joignable. |
| 19 · Rôles | Moyenne | Les données JSON sont validées. Elles ne prouvent pas à elles seules la structure du rôle, sa dépendance ou la précédence. | Associer `tests/verify.yml` au contrôle des fichiers defaults, vars et meta et à un rejeu sur base propre. |
| 20 · Collections | Moyenne | Le rendu et la source chrony optionnelle sont vérifiés. Le rendu peut être produit sans installer le rôle demandé. | Conserver en complément les preuves `ansible-galaxy collection list`, `ansible-doc -t role` et la trace d’installation depuis l’archive. Le volet RPM demeure distinct. |
| 21 · Vault | Moyenne | Le test compare une empreinte et les droits. Il ne prouve pas à lui seul l’absence de fuite dans une commande particulière. | Garder le contrôle avec `--diff` sur une valeur synthétique et l’inspection de l’en-tête du Vault. Le test distant utilise un fichier root:root 0600. |
| 22 · Navigator | Haute | Le contrôle de versions peut réussir en natif sur localhost. Il ne démontre ni le runtime OCI ni SSH distant. | Conserver le test natif et la preuve d’image hors de la note d’intégration. Le parcours distant et la validation d’agent/known_hosts relèvent du lot Navigator. |
| 23 · VS Code | Haute | Un Git et un Core corrects sur localhost suffisent. Le test ne prouve ni le conteneur ni le push dans le remote pratique. | Collecter séparément l’identité d’image et le SHA du second clone. Le contrôle automatisé depuis Dev Containers relève du lot Navigator/VS Code. |
| 24 · Synthèse | Haute | Les tests importés partagent les mêmes limites. Le contrôle acceptait un parc tronqué, et le stockage facultatif n’exigeait pas de preuve du PV prévu. | `scripts/test-vms.sh` exige trois alias et teste les récapitulatifs. La variante fournit p15_disk aux vérifications. Vérifier depuis un véritable snapshot propre. |

## Compatibilité et non-idempotence intentionnelle

Core 2.16 fournit `ansible-playbook --list-hosts` et le callback stdout default avec `rescued` et `ignored`. Le script compare le parc prévu par le vérificateur, le parc prévu par le déploiement et les trois récapitulatifs. Il refuse les sélections par tâches qui serviraient à ne lancer qu’un précontrôle. `--limit` demeure disponible pour un sous-parc voulu. Pour une flotte de référence, `--expect-hosts` détecte aussi un inventaire auquel il manque un alias. [CLI Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/cli/ansible-playbook.html)

Le reboot confirmé du projet 00, l’extension volontaire du projet 15 et les incidents simulés du projet 07 produisent des preuves spécifiques. Ils s’exécutent séparément d’un verdict de convergence normale. Le premier passage accepte les changements nécessaires. Le second et la vérification exigent zéro changement et aucun échec ignoré ou récupéré. Les handlers du projet 08 restent déclenchés uniquement par une modification.

Les options utilisées par `lvol`, `filesystem` et `mount` sont présentes dans les collections épinglées. `shrink: false` et `force: false` restent en place. L’agrandissement XFS est demandé après montage. [lvol 10.7.0](https://raw.githubusercontent.com/ansible-collections/community.general/10.7.0/plugins/modules/lvol.py) · [filesystem 10.7.0](https://raw.githubusercontent.com/ansible-collections/community.general/10.7.0/plugins/modules/filesystem.py) · [mount 1.6.2](https://raw.githubusercontent.com/ansible-collections/ansible.posix/1.6.2/plugins/modules/mount.py)

## État des preuves

Le [journal](validation.md) sépare les exécutions locales et les essais sur VM. **BLOCKED** pour les essais sur VM RHEL 10 sans parc accessible. Depuis le parc préparé, utiliser le [protocole d’intégration](audit.md) et les [scénarios LVM](../projects/15-storage-lvm/02-guided-lab.md).

## Lot 2 · Projets de référence 04 à 06

| Projet | Lacune traitée | Preuve ajoutée à la suite locale |
| --- | --- | --- |
| 04 | Rendu YAML/Jinja, répartition contrôleur/cible et états de tâche | Deux copies du même contenu dans un répertoire temporaire, lecture des octets et assertion sur les changements |
| 05 | Sources, ordre d’évaluation, types et données d’un hôte hors sélection | Valeurs tracées de l’inventaire au JSON, comparaison du noyau à `setup` et aller-retour JSON |
| 06 | Forme de `results`, filtrage, sélection par groupe et relances | Assertions sur deux alias locaux, succès de `until` sur fichier présent et échec attendu sur fichier absent |

Le [modèle de cours](pedagogy.md) accompagne les trois projets pour la revue pédagogique. Les déploiements, rejeux et vérifications sur RHEL 10 restent **BLOCKED** dans le [journal de validation](validation.md).

Un essai Ansible local a chargé la vraie tâche incluse du projet 15 et confirmé que son garde refuse le chemin non stable avant toute lecture de disque. Cet essai a permis de corriger le chemin relatif du script après l’extraction des tâches. Une table fstab synthétique a confirmé le format JSON de l’entrée swap. Les tests de géométrie, de capacité et de préservation des métadonnées utilisent des réponses natives simulées.

## Contre-expertise du lot 1.1

### Projet 15 · Objet Git et contrôle exécuté

Le commit publié `463d082ca136a8bca017109490480381db660e56` référence le blob `bfb9e843f9f54838abca0dfb619488352a206155` pour `projects/15-storage-lvm/solution/site.yml`. Avant correction, `git hash-object -- projects/15-storage-lvm/solution/site.yml` renvoyait la même valeur. GitHub a renvoyé ce SHA et ces mêmes lignes pour la lecture du fichier par commit. [Fichier publié](https://github.com/davidnhn/EX294-RHCE/blob/463d082ca136a8bca017109490480381db660e56/projects/15-storage-lvm/solution/site.yml)

```text
$ git show 463d082ca136a8bca017109490480381db660e56:projects/15-storage-lvm/solution/site.yml
…
          - "p15_data_size is match('^[2-8]g)"
          - "not ansible_check_mode"

    - name: Installer LVM et les outils de systèmes de fichiers sur la VM
      ansible.builtin.dnf:
        name: [parted, lvm2, xfsprogs, e2fsprogs, util-linux]
        state: present)"
          - "not ansible_check_mode"

    - name: Installer LVM et les outils de systèmes de fichiers sur la VM
      ansible.builtin.dnf:
        name: [parted, lvm2, xfsprogs, e2fsprogs, util-linux]
        state: present
…
```

Le remplacement JavaScript du lot 1 a interprété `$'` dans la chaîne de remplacement comme le suffixe du texte source, ce qui explique le fragment dupliqué. Le blob corrigé `ad707f91764b684806060a1d31040402a9fbb00e` contient l’expression attendue et une seule tâche DNF avec `state: present`.

Le job `static` de la CI 47141575804 a réussi sur le blob erroné. Le YAML restait lisible, avec l’assertion Jinja2 sous forme de chaîne et le mauvais état DNF absorbant la ligne suivante comme continuation de scalaire. Le lint et `--syntax-check` ne rendent pas cette condition et ne lancent pas la validation des arguments de la tâche DNF sur la VM. Les tests précédents exécutaient le garde Python et les fixtures de stockage, sans exécuter la tâche assert de ce playbook. Le test ajouté charge l’assertion réelle et l’évalue avec Ansible sur localhost pour quatre tailles admises et cinq rejetées. Il vérifie séparément l’unicité de la tâche DNF et l’état autorisé par le module installé. [CI du lot 1](https://github.com/davidnhn/EX294-RHCE/actions/runs/47141575804)

Les nouveaux tests simulés couvrent la propriété et le mode du marqueur, le changement de disque, les tailles et types inattendus et les données natives insuffisantes. Les nouvelles réservations associent l’alias à la capacité et aux identifiants WWN et série disponibles. Les anciennes réservations restent compatibles avec les contrôles du lot 1. L’alias seul ne permet pas de reconnaître un disque différent si un hyperviseur réutilise cet alias et ne fournit aucun identifiant distinct. Le chemin noyau dynamique et l’UUID du PV, qui apparaît après la préparation, ne servent pas à identifier le disque vierge.

### Projet 16 · Contrôle des exports actifs

Le vérificateur interroge `exportfs -s` sur infra01. Il exige exactement les hôtes IPv4 du groupe `webservers`, les options `ro` et `root_squash`, et refuse les entrées contradictoires, les réseaux et jokers, les doublons et les exports recouvrant le répertoire de l’exercice. La fixture positive et la fixture de dérive montrent qu’un montage client en `ro` donne des résultats identiques sur le client alors que le contrôle côté serveur rejette l’export devenu `rw`. Sur les clients, autofs doit être actif et activé. [Format et rôle d’exportfs](https://www.man7.org/linux/man-pages/man8/exportfs.8.html)

### Convergence · Configuration effective et limites

Avant le premier playbook, le script lit `ansible-config dump --only-changed --format json` et refuse une sélection partielle via `TAGS_RUN` ou `TAGS_SKIP`. Le contrôle couvre `ANSIBLE_RUN_TAGS`, `ANSIBLE_SKIP_TAGS` et la section `[tags]` d’ansible.cfg selon leur précédence effective. `--expect-hosts` reste la preuve explicite du parc attendu quand un inventaire ou `--limit` peut le réduire. [Configuration Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/reference_appendices/config.html)

Un récapitulatif agrège les résultats par hôte. Une tâche exécutée, comme un contrôle d’identité, suffit à faire apparaître un hôte même si une tâche métier est écartée par `when`. Les tâches marquées `never` restent soumises à la sémantique normale d’Ansible. Le contrôle de convergence doit donc être accompagné d’un vérificateur indépendant qui exige l’état voulu sur chaque hôte.

La suite complète sous WSL a confirmé les 77 points d’entrée de playbooks, le lint sur 90 fichiers, les 38 tests unitaires et les sept rejets attendus de la suite statique. Le garde Ansible local a accepté `2g`, `3g`, `6g` et `8g`, puis refusé `1g`, `9g`, `2gb`, `2gabc` et la chaîne vide sur l’assertion de taille. Le test DNF a confirmé `present` avec la documentation du module installé. Sur localhost, une convergence normale a abouti et deux essais de sélection partielle ont été bloqués avant lancement. Les tests de stockage et d’exports utilisent des fixtures. Les essais sur les VM RHEL 10 restent **BLOCKED**.
