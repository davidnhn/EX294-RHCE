# Autoévaluation · Méridien

Cochez les preuves après les avoir reproduites. Gardez une trace horodatée avec le SHA ou le snapshot et masquez les secrets. Les 75 points ci-dessous correspondent aux revues du barème. Reportez séparément les contrôles d’état du correcteur et ne convertissez pas cette fiche en preuve de correction indépendante.

| Preuve | Geste et observation | Preuve minimale et réussite | Faux positif | Points |
| --- | --- | --- | --- | ---: |
| `registered-result` | Jouer le rapport, comparer `uname -r`, la sortie de tâche et le champ `kernel`. | Valeurs identiques et `changed=0` sur la lecture. | Un noyau écrit en dur ou lu sur le contrôleur. | 6 |
| `templated-render` | Changer un contact sur un clone et rejouer. | Le champ demandé change, le repli de web02 et l’ordre des alias restent corrects. | Un fichier modifié à la main. | 12 |
| `rpm-source` | Comparer `sha256sum` de la clé avec la référence et inspecter la transaction DNF. | URL locale, clé vérifiée, transaction bornée au dépôt et signature maintenue. | Le paquet était déjà installé ou `gpgcheck` est désactivé. | 8 |
| `profile-map` | Comparer la liste effective par groupe et `rpm -q` après application. | Profils distincts et paquet hors sujet toujours présent. | Déduire la sélection des seuls groupes déclarés. | 6 |
| `membership-preserved` | Relever secondaire existant avant et après `id -nG` sur un clone. | Groupe existant et groupe de dépôt figurent ensemble. | Un essai partant d’un compte sans groupe secondaire. | 4 |
| `vault-use` | Fournir le Vault de séance à l’exécution et comparer les empreintes privées attendues. | En-tête Vault et correspondance des empreintes sans montrer le hash du compte. | Chiffrement d’un fichier jamais consommé. | 4 |
| `vault-traces` | Jouer avec `--diff` sur une fixture synthétique et inspecter les traces. | Aucune valeur protégée ou valeur dérivée exposée. | Vérifier seulement le fichier de log du second passage inchangé. | 4 |
| `ssh-key` | Relever les empreintes publiques autorisées avant et après. | Clé remise ajoutée et anciennes clés présentes. | Un accès qui fonctionne uniquement via l’ancienne clé. | 4 |
| `handlers-replay` | Changer un paramètre du fragment HTTP sur un clone, puis rejouer deux fois. | Validation de syntaxe, un rechargement sur modification, aucun sur le passage suivant. | Un rechargement forcé à chaque exécution. | 6 |
| `storage-exclusions` | Comparer les relevés protégés des disques exclus autour de l’allocation attestée. | Même identité, topologie, UUID, formats et appartenance LVM. | Comparer seulement les lettres `/dev/sdX`. | 6 |
| `role-reuse` | Exercer le même rôle avec profils quais et archives. | Deux rendus distincts et même rôle paramétré. | Deux fichiers littéraux distribués séparément. | 6 |
| `convergence` | Rejouer le parcours complet sur les trois VM. | `changed=0` sur chaque cible et tous les contrôles d’état réussis. | Un `--limit` qui écarte le stockage ou les web. | 4 |
| `reconstruction` | Restaurer la base avec l’opérateur puis repartir des mêmes références, de la réserve et des livrables. | Tous les états reviennent avec les entrées attestées. | Rejouer sur un instantané pris après configuration. | 5 |
