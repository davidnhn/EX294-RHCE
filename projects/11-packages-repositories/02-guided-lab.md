# TP · Paquets, dépôts et signatures

## Comparer provenance et installation

Sur `infra01` préparée, relevez `dnf repolist --enabled` et `rpm -q tree` avant le TP. Après le déploiement, retrouvez `ex294-lab` et le NVR installé avec `rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}\n' tree`. Expliquez un cas où une version est disponible mais la demande ne change aucun paquet.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez `.lab/rpmrepo/` avec repodata, les RPM et key.asc. Travaillez avec la trame dans une branche d’exercice.

1. Créez `.lab/rpmrepo/`. Téléchargez `tree` (ou un RPM de test signé) et les dépendances nécessaires du dépôt natif. Par exemple, utilisez `dnf download --resolve --alldeps --destdir .lab/rpmrepo tree` avec le plugin download. Préparez `repodata` avec `createrepo_c .lab/rpmrepo`.
2. Placez la clé publique correspondante sous `.lab/rpmrepo/key.asc`. Vérifiez la signature du RPM avec `rpmkeys --checksig --verbose paquet.rpm` et comparez l’empreinte publiée. Le projet utilise une clé de signature pour les paquets retenus.
3. Déclarez un dépôt local via `yum_repository`, importez la clé avec `rpm_key`, puis limitez la transaction à ce dépôt. Si vous choisissez un autre RPM, fournissez `p11_package` également au correcteur.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/11-packages-repositories/solution/site.yml -e p11_key_fingerprint=EMPREINTE_APPROUVEE
ansible-playbook projects/11-packages-repositories/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
