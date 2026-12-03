# Fiche SSH et sudo

| Besoin | Commande |
| --- | --- |
| Afficher les clés de l’agent | `ssh-add -l` |
| Observer la connexion | `ssh -vv utilisateur@adresse` |
| Tester la cible et Python | `ansible managed -m ansible.builtin.ping` |
| Distinguer Python et SSH | `ansible web02 -m ansible.builtin.raw -a '/usr/bin/python3 --version'` |
| Contrôler la syntaxe sudoers | `visudo -cf chemin` |
| Demander l’élévation | `ansible web01 -b -K -m ansible.builtin.command -a 'id -u'` |

## Aide hors ligne et pièges

`man ssh`, `man ssh-keygen`, `man visudo`, `ansible-doc ansible.builtin.ping` et `ansible-doc -s ansible.builtin.raw`. Vérifiez l’identité d’hôte avant de conclure à une erreur de clé utilisateur.

## Révision active

1. Que prouve la clé publique du serveur ?
2. Où conserver la clé privée ?
3. Pourquoi SSH peut-il fonctionner alors que ping Ansible échoue ?
4. Que mesure `sudo -n id -u` ?
5. À quoi correspond `%s` dans `validate` ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
