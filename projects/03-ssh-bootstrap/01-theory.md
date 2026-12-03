# SSH, Python et élévation

**Prérequis** — consoles et empreintes du projet 00, inventaire du projet 02, compte opérateur.

**Objectifs** — attribuer une panne à l’une des couches route, identité, authentification, Python ou élévation.

- **HIGH** — confiance SSH et élévation protégée.
- **MEDIUM** — diagnostic Python et validation sudoers.
- **LOW** — cycle de vie de plusieurs clés du laboratoire.

## Isoler le premier contrôle qui échoue

Le contrôleur sélectionne l’alias, l’adresse, la clé privée et l’utilisateur. Le serveur présente sa clé d’hôte, vérifie la signature de l’utilisateur, puis exécute la commande. Après cette connexion, Python permet au module de tourner et sudo peut changer l’identité du processus. Notez le premier résultat divergent.

| Observation | Diagnostic à vérifier ensuite |
| --- | --- |
| Empreinte incohérente | Comparer avec la console de la VM avant toute acceptation |
| `Permission denied (publickey)` | Utilisateur, identité proposée par le client et fichier autorisé sur la VM |
| `ssh … id -un` fonctionne mais Ansible ping échoue | Interpréteur indiqué, puis environnement Python de la VM |
| `ping` réussit mais `sudo -n id -u` échoue | Politique d’élévation du compte et validation du fichier sudoers |

Dans un déploiement, `validate: '/usr/sbin/visudo -cf %s'` vérifie le fichier temporaire sur la cible avant la mise en place. `%s` représente son chemin. Dans le vérificateur, `id -un` et `id -u` observent réellement l’identité. Ces lectures gardent `changed_when: false`.

La clé d’hôte identifie le serveur et se vérifie dans `known_hosts`. La paire de l’utilisateur authentifie le client. La clé privée reste sur `control`. L’agent SSH répond aux demandes de signature lorsque la clé a été chargée, et la clé publique est placée dans `authorized_keys` sur la cible.

`ansible_user` résout l’identité de connexion. `become: true` demande une élévation avec le mécanisme sudo défini dans `ansible.cfg`. `become_user` permet de choisir l’identité après élévation. Le compte dédié de ce laboratoire reçoit un sudo sans mot de passe, limité au contexte de ces VM isolées. Les modules Ansible exécutés par Python peuvent réaliser des opérations variées. Une liste sudoers de quelques binaires ne suffit généralement pas à exécuter des modules arbitraires. Gardez cette politique propre au laboratoire et le compte opérateur disponible pour la récupération.

`ansible.builtin.ping` ouvre la connexion et exécute du Python. `raw` envoie une commande avant que le Python de la cible soit utilisable. Réservez-le au diagnostic et à l’amorçage nécessaire. `--ask-pass` sollicite un mot de passe SSH et `--ask-become-pass` un mot de passe d’élévation. Un seul mot de passe become est demandé par invocation, donc initialisez les VM une par une si leurs mots de passe diffèrent.
