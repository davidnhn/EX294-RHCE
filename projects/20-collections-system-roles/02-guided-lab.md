# TP · Galaxy, collections et rôles système RHEL

## Installer un artefact sans toucher aux collections habituelles

Créez `work=$(mktemp -d)`. Construisez le tarball comme ci-dessous avec `--output-path "$work"` et installez-le avec `-p "$work/runtime"`. Comparez `ansible-galaxy collection list -p "$work/runtime"` et le manifeste dans le tarball. Pour un play local, utilisez `ANSIBLE_COLLECTIONS_PATH="$work/runtime"` et donnez au rôle `notice_path` sous ce même dossier temporaire.

## Collection d’exercice et rôle système

Depuis la racine du dépôt sur le contrôleur, préparez le tarball de la collection renfermant le rôle notice. Travaillez avec la trame dans une branche d’exercice.

1. Créez `.lab/20` et construisez la collection locale avec `ansible-galaxy collection build projects/20-collections-system-roles/solution/content/collection --output-path .lab/20`. Sur un contrôleur propre, installez `.lab/20/labops-training-1.0.0.tar.gz` avec `ansible-galaxy collection install CHEMIN` puis contrôlez `ansible-galaxy collection list`.
2. Installez les collections épinglées avec `ansible-galaxy collection install -r requirements.yml`. Pour pratiquer hors ligne, préparez `ansible-galaxy collection download -r requirements.yml -p .lab/20/downloads` et utilisez les tarballs et le requirements local généré.
3. Sous RHEL, installez `rhel-system-roles` avec DNF. Relevez `rpm -q rhel-system-roles` et repérez ses guides avec `rpm -ql rhel-system-roles | grep /usr/share/doc`. Exécutez le volet temps en ajoutant `-e p20_use_system_role=true -e p20_ntp_address=ADRESSE_NTP` à la solution et au test.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/20-collections-system-roles/solution/site.yml
ansible-playbook projects/20-collections-system-roles/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
