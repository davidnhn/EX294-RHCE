# Validation indépendante et reconstruction

Exécutez [verify.yml](verify.yml) depuis la seconde copie issue du **même SHA**. Séparez les attentes de l’état observé. Donnez au contrôle l’inventaire attesté, les paramètres opérateur approuvés et l’empreinte du jeton calculée à partir du Vault. Le vérificateur n’a besoin ni du mot de passe Vault ni du jeton en clair.

```bash
cd -- "$trusted"
ansible-playbook --list-hosts verify.yml
ansible-playbook -u "$lab_user" verify.yml -e "@$inputs/operator.yml" \
  -e "@$inputs/reference.yml"
```

La vérification effectue des lectures, dont la lecture autofs qui déclenche le montage prévu. Elle contrôle les trois identités, les propriétés effectives, les services individuels, le pare-feu runtime et permanent, les contextes, les exports servis, les montages noyau et fstab, ainsi que l’intégrité du catalogue archivé. Le contrôle de stockage natif est exécuté si le scénario de séance l’active. La provenance du rôle officiel et les signatures réellement utilisées à l’installation sont des observations de séance à relever séparément.

## Convergence

Dans le workspace de travail, lancez un passage initial puis un rejeu complet avec les mêmes entrées. Si le contrôle de convergence du parcours est disponible (`scripts/check-convergence.sh`), il peut lancer le play et le vérificateur enchaînés, en exigeant les trois alias. Dans la copie autonome, le protocole manuel équivalent part des deux commandes distinctes.

1. Confirmez d’abord la configuration et la liste d’hôtes de chaque play. Utilisez `ansible-config dump --only-changed` et vérifiez les surcharges de tags.
2. Exécutez deux fois `site.yml` sans filtre ni mode check. Sur le deuxième passage, exigez `changed=0`, `failed=0`, `unreachable=0` pour les trois alias.
3. Exécutez les sondes d’état depuis la copie de confiance. Vérifiez que la portion facultative a suivi la valeur booléenne du scénario, en distinguant état absent et portion volontairement écartée. Un récapitulatif seul ne démontre ni les branches réellement visitées ni les services observables.

## Dérives contrôlées

Depuis la **console de la seule VM attestée**, une dérive à la fois sur un clone ou snapshot jetable. Le dépôt signé, le jeton privé, les clés d’accès opérateur, les zones d’administration et les disques exclus ne servent pas de matériel pour ces dérives.

| Dérive | Signal initial | Réparation et preuve |
| --- | --- | --- |
| Sur web01, remplacer le texte de `/srv/ex294-enterprise-www/status.txt` par une chaîne synthétique. | HTTP répond 200 avec un contenu incorrect. | Rejouer. La page redevient exacte depuis infra01 et le second passage est stable. |
| Sur infra01, arrêter **seulement** `ex294-enterprise-backup.timer`. | Le service de minuterie est inactif alors que l’archive reste présente. | Rejouer. Vérifier `systemctl is-active`, `is-enabled` et le prochain déclenchement. |
| Sur infra01, remplacer l’archive du scénario par un petit fichier texte dans son dossier privé. | Le lecteur de l’archive refuse le flux et le vérificateur échoue. | Rejouer. Extraire uniquement `catalog.txt` vers un fichier temporaire et comparer le SHA-256. |

## Redémarrer et reconstruire

Relevez les trois `boot_id` dans les messages du vérificateur. Enregistrez leurs valeurs dans un fichier de preuve indépendant portant le mapping `enterprise_previous_boots` avec les clés `web01`, `web02` et `infra01`. Faites redémarrer les VM par l’opérateur avec l’accès console. **Vérifiez avant de rejouer** `site.yml`. Relancez le vérificateur avec `-e "@$inputs/previous-boots.yml"`, attendez les services utiles et exigez trois nouveaux identifiants.

Pour la reconstruction, restaurez un snapshot `03-ready` distinct. L’opérateur réinstalle les prérequis externes et reprend les mesures de confiance SSH. S’il active le stockage, il prépare le disque vide et la réservation correspondante à la console d’infra01. Déployez depuis l’export du SHA relevé, puis vérifiez et rejouez. Gardez SHA, références d’artefacts, boot IDs, récapitulatifs et preuves de dérive **hors** du snapshot.

## À constater sur les VM au lot 9

- Préparer les trois VM avec le dépôt signé, les services de bootstrap et le RPM officiel. Relever son NEVRA et lire son README SELinux. Constater une transaction réelle sur snapshot propre.
- Exécuter le projet sans disque, puis sur un clone avec le disque réellement réservé. Observer les refus d’un alias de disque invalide, d’une réservation absente et d’un stock déjà occupé. Comparer les disques exclus.
- Vérifier les accès, la délégation positive et négative, Apache depuis le chemin privé, les zones runtime et permanentes, SELinux enforcing et les deux clients NFS après reboot.
- Suivre un déclenchement du timer, restaurer le fichier et appliquer les dérives de formation sous contrôle de l’opérateur.
- Répéter une validation avec Core, Navigator natif et l’EE dont l’identifiant est vérifié. Confirmer source du rôle RHEL et vérification SSH dans l’EE. Observer l’ouverture graphique du Dev Container.
- Valider Aurore, Méridien et Sillage en conditions opérateur, dont les nouvelles sondes sous sudo et les preuves graphiques. Conserver les scores et états BLOCKED séparément.

L’intégration RHEL 10, le redémarrage, la reconstruction et les preuves graphiques restent **BLOCKED** tant que les environnements annoncés ne sont pas disponibles.
