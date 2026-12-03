# TP · Navigator et Execution Environments

## Identifier le runtime sans dépendre d’un moteur OCI

Avec la configuration native de la racine, prédisez le Python affiché. Lancez `ansible-navigator settings --effective -m stdout` puis `ansible-navigator run projects/22-navigator-ee/solution/site.yml -m stdout -i localhost,`. Lisez aussi `ansible-navigator doc ansible.builtin.copy -m stdout`. Quand l’image du TP est disponible, répétez les mêmes observations avec l’EE activé et relevez le chemin et l’identifiant d’image.

## Exécuter dans l’image du parcours

Depuis la racine du dépôt sur le contrôleur, préparez l’image d’exercice construite à partir d’UBI 9 et la configuration dédiée. Travaillez avec la trame dans une branche d’exercice.

1. Installez Podman avec les paquets du système sur control. Exécutez `bash projects/22-navigator-ee/solution/build-ee.sh`. Relevez les identifiants sous `.lab/22/` et ajoutez `podman save` à votre préparation hors ligne si nécessaire.
2. Exécutez la solution d’abord avec la configuration native de la racine. Activez ensuite l’EE en exportant `ANSIBLE_NAVIGATOR_CONFIG=$PWD/projects/22-navigator-ee/solution/config/ansible-navigator.yml`. Consultez `ansible-navigator settings --effective`, `images`, `collections`, `inventory --graph` et `doc community.general.ini_file -m stdout`.
3. Exécutez les deux playbooks ci-dessous depuis le même runtime et vérifiez les versions. Pour une séance distante, montez un known_hosts de laboratoire vérifié et transmettez l’accès à l’agent SSH suivant la documentation du moteur. Comparez au test local avant toute écriture distante.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-navigator run projects/22-navigator-ee/solution/site.yml -m stdout -i localhost,
ansible-navigator run projects/22-navigator-ee/tests/verify.yml -m stdout -i localhost,
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
