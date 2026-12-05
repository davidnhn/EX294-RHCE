# TP · Paquets, dépôts et signatures

## Comparer provenance et installation

Sur `infra01` préparée, relevez `dnf repolist --enabled` et `rpm -q tree` avant le TP. Après le déploiement, retrouvez `ex294-lab` et le NVR installé avec `rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}\n' tree`. Expliquez un cas où une version est disponible mais la demande ne change aucun paquet.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez `.lab/rpmrepo/` à partir du [dépôt hors ligne](../../docs/offline-rhel10.md). Gardez ensemble les RPM originaux, `repodata/repomd.xml` et sa signature. Travaillez avec la trame dans une branche d’exercice.

1. Téléchargez `tree` et ses dépendances depuis les sources approuvées, en suivant la procédure RPM hors ligne. Générez les métadonnées et signez-les après le dernier changement de contenu.
2. Conservez `repo-key.asc` et placez sous `key.asc` la clé publique Red Hat qui signe les RPM du scénario. Si `rpm-keys.asc` du bundle contient plusieurs clés, extrayez la clé approuvée qui signe les RPM retenus. Contrôlez séparément l’empreinte OpenPGP du signataire des RPM et le SHA-256 du fichier de clé des métadonnées.
3. Configurez `gpgcheck=1` et `repo_gpgcheck=1`, importez la clé RPM avec `rpm_key`, puis limitez la transaction à ce dépôt. Si vous choisissez un autre RPM, fournissez `p11_package` également au correcteur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
read -r -p 'Empreinte OpenPGP approuvée des RPM · ' fingerprint
read -r -p 'SHA-256 attesté de repo-key.asc · ' metadata_sha
ansible-playbook projects/11-packages-repositories/solution/site.yml \
  -e "p11_key_fingerprint=$fingerprint" -e "p11_metadata_key_sha256=$metadata_sha"
ansible-playbook projects/11-packages-repositories/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
