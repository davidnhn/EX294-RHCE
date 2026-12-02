# Navigator et Execution Environments

Navigator orchestre le programme Ansible qui s’exécute dans l’environnement choisi. Sans EE, le venv du contrôleur fournit le runtime. Avec EE, les collections, Python, outils système et version de Core viennent de l’image, même si les fichiers du projet sont montés depuis l’hôte.

Une étiquette d’image peut bouger. Le script enregistre le digest réel de la base utilisée et l’identité de l’image construite. La base UBI et le runtime assemblé ici reproduisent les versions utiles du parcours. Les EE Red Hat pour AAP sont des images fournies séparément par leur registre.

[Navigator](https://docs.ansible.com/projects/navigator/) · [EE avec AAP 2.6](https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/get_started-con_gs_execution_env)
