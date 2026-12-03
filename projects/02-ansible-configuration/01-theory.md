# Résolution de configuration et sélection des hôtes

**Prérequis** — contrôleur Linux ou WSL, venv du parcours et notion d’adresse réseau.

**Objectifs** — construire un inventaire et expliquer la source de configuration et les cibles effectivement sélectionnées.

- **HIGH** — inventaire, groupes, motifs de sélection et configuration effective.
- **MEDIUM** — documentation Navigator et comparaison INI/YAML.
- **LOW** — tests de détection de configuration sur plusieurs répertoires.

## Résoudre d’abord le fichier, puis l’hôte

`ansible --version` donne le fichier de configuration retenu. `ansible-config dump --only-changed` indique la valeur et l’origine des réglages modifiés. `ansible-inventory -i inventory.yml --host web01` renvoie les données d’un alias sous forme de dictionnaire. Avec `ansible_host: 192.168.56.11`, la chaîne `web01` reste le nom dans les plays. Le champ `ansible_host` fournit l’adresse de connexion. `ansible web01 -m ansible.builtin.ping` teste la connexion Ansible et le Python de la cible. `ansible web01 --list-hosts` teste uniquement la sélection côté contrôleur.

Pour lire `managed:&webservers:!web02`, prenez la liste de `managed`, gardez les membres de `webservers` et retirez `web02`. Dans l’inventaire fourni on obtient la liste d’un seul alias `web01`. Inventaire lu et runtime choisi sont deux preuves distinctes lorsque Navigator utilise une image.

Core charge le premier fichier utilisable parmi `ANSIBLE_CONFIG`, `ansible.cfg` dans le répertoire courant, `~/.ansible.cfg` et `/etc/ansible/ansible.cfg`. Un répertoire courant modifiable par tous empêche le chargement automatique de son fichier. Préférez un clone Linux privé. `ansible --version` affiche le fichier effectif et `ansible-config dump --only-changed` donne les valeurs modifiées avec leur origine. [Configuration officielle](https://docs.ansible.com/projects/ansible-core/2.16/reference_appendices/config.html)

Un alias identifie l’hôte dans les plays. `ansible_host` fournit l’adresse réelle. Les variables communes appartiennent à `group_vars` et les exceptions à `host_vars` situés à côté de la source d’inventaire. Avec cette hiérarchie, `web02` reçoit le même utilisateur que `web01` et une équipe différente. Pour comparer des inventaires, chargez les deux séparément. Charger simultanément les deux fichiers masque un écart de groupe ou de variable.

Navigator a son propre fichier de configuration. Le mode stdout imprime les résultats dans le terminal. Avec EE désactivé, les binaires du venv actif servent à l’exécution. Avec EE activé, l’image choisie fournit un autre runtime. `settings --effective` et la version de Core permettent de vérifier ce qui a réellement été chargé. [Configuration Navigator](https://docs.ansible.com/projects/navigator/settings/)
