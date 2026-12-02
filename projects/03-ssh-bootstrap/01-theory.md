# SSH, Python et élévation

La clé d’hôte identifie le serveur et se vérifie dans `known_hosts`. La paire de l’utilisateur authentifie le client. La clé privée reste sur `control`. L’agent SSH répond aux demandes de signature lorsque la clé a été chargée, et la clé publique est placée dans `authorized_keys` sur la cible.

`ansible_user` résout l’identité de connexion. `become: true` demande une élévation avec le mécanisme sudo défini dans `ansible.cfg`. `become_user` permet de choisir l’identité après élévation. Le compte dédié de ce laboratoire reçoit un sudo sans mot de passe, limité au contexte de ces VM isolées. Les modules Ansible exécutés par Python peuvent réaliser des opérations variées. Une liste sudoers de quelques binaires ne suffit généralement pas à exécuter des modules arbitraires. Gardez cette politique propre au laboratoire et le compte opérateur disponible pour la récupération.

`ansible.builtin.ping` ouvre la connexion et exécute du Python. `raw` envoie une commande avant que le Python de la cible soit utilisable. Réservez-le au diagnostic et à l’amorçage nécessaire. `--ask-pass` sollicite un mot de passe SSH et `--ask-become-pass` un mot de passe d’élévation. Un seul mot de passe become est demandé par invocation, donc initialisez les VM une par une si leurs mots de passe diffèrent.
