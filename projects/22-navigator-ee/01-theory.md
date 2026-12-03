# Navigator et Execution Environments

**Prérequis** — projets 02 et 20, venv local du parcours et image du projet pour la phase EE.

**Objectifs** — identifier runtime et inventaire effectifs, puis expliquer pourquoi un module peut être disponible dans un seul environnement.

- **HIGH** — Navigator, inventaire et documentation de module dans le runtime choisi.
- **MEDIUM** — image, collections et Python de l’EE.
- **LOW** — archivage OCI et passage vérifié de la connexion SSH.

## Distinguer l’outil d’orchestration de son runtime

Le terminal lance Navigator. En mode natif, Core et son interpréteur sont ceux du venv. Avec EE, Navigator lance un conteneur. Le checkout peut être monté dans le conteneur, mais Python, Core et les collections viennent de l’image et des chemins qu’il expose. Sur `hosts: localhost` avec une connexion locale, la tâche du mode EE s’exécute dans le conteneur. Sur une cible SSH, le contrôleur Ansible dans l’EE prépare l’appel et l’exécutable distant tourne sur la VM. L’accès à l’agent SSH et aux clés d’hôte vérifiées doit exister dans ce runtime.

Le [play de mesure](solution/site.yml) lit `ansible_version.full`, chaîne de version, et `ansible_playbook_python`, chemin de l’interpréteur employé par Core. Comparez au résultat de `settings --effective` et, en EE, à l’identité de l’image. Pour un module absent, `ansible-navigator doc` et `collections` permettent de vérifier sa présence dans le runtime courant. Réinstaller sur l’hôte ne modifie pas l’image.

Navigator orchestre le programme Ansible qui s’exécute dans l’environnement choisi. Sans EE, le venv du contrôleur fournit le runtime. Avec EE, les collections, Python, outils système et version de Core viennent de l’image, même si les fichiers du projet sont montés depuis l’hôte.

Une étiquette d’image peut bouger. Le script enregistre le digest réel de la base utilisée et l’identité de l’image construite. La base UBI et le runtime assemblé ici reproduisent les versions utiles du parcours. Les EE Red Hat pour AAP sont des images fournies séparément par leur registre.

[Navigator](https://docs.ansible.com/projects/navigator/) · [EE avec AAP 2.6](https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/get_started-con_gs_execution_env)
