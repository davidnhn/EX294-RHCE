# Correction · Installer un profil de paquets depuis un dépôt signé

Préparez le dépôt comme au [TP de base](../02-guided-lab.md) en téléchargeant ensemble les trois paquets avec leurs dépendances dans `.lab/rpmrepo`. Vérifiez les signatures des RPM et signez `repomd.xml` en suivant la [procédure hors ligne](../../../docs/offline-rhel10.md). Pour `tree`, relevez `VERSION-RELEASE` avec `rpm -qp --qf '%{VERSION}-%{RELEASE}\n' CHEMIN_RPM_TREE`. Sur le snapshot de preuve, `tree` doit être absent pour observer une installation réelle.

```bash
p=projects/11-packages-repositories
read -r -p 'Empreinte approuvée de key.asc : ' fingerprint
read -r -p 'SHA-256 attesté de repo-key.asc · ' metadata_sha
read -r -p 'VERSION-RELEASE de tree : ' tree_version
args=(-e "p11_key_fingerprint=$fingerprint" -e "p11_metadata_key_sha256=$metadata_sha" \
  -e "p11_deploy_tree_version=$tree_version")
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/deployment.yml" "$p/tests/deployment.yml" "${args[@]}"
```

Le [corrigé](deployment.yml) transforme le rôle d’inventaire en clé de dictionnaire. Par exemple `webservers` donne `['jq']`. La concaténation avec `['tree-' ~ version]` produit la liste de la transaction. L’installation reste limitée à `ex294-l3`. Le [contrôle](../tests/deployment.yml) lit un nouveau résultat RPM et analyse la section du fichier de dépôt par le parseur INI.

Sur la VM, utilisez `dnf --disablerepo='*' --enablerepo=ex294-l3 list --available ex294-l3-paquet-absent`. La source est lisible et le paquet n’existe pas. Puis utilisez `dnf --disablerepo='*' --repofrompath=ex294-l3-panne,file:///var/tmp/ex294-11-inexistant --enablerepo=ex294-l3-panne --setopt=ex294-l3-panne.gpgcheck=1 --setopt=ex294-l3-panne.skip_if_unavailable=0 list --available tree`. Relevez cette fois l’erreur de métadonnées. Le dépôt de panne est temporaire à cette invocation. Confirmez à nouveau le NVR installé avec `rpm -q tree`.

[Revenir à l’énoncé](../07-deployment.md)
