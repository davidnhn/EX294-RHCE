# Fiche SSH et sudo

| Besoin | Commande |
| --- | --- |
| Afficher les clés de l’agent | `ssh-add -l` |
| Observer la connexion | `ssh -vv utilisateur@adresse` |
| Tester la cible et Python | `ansible managed -m ansible.builtin.ping` |
| Distinguer Python et SSH | `ansible web02 -m ansible.builtin.raw -a '/usr/bin/python3 --version'` |
| Contrôler la syntaxe sudoers | `visudo -cf chemin` |
| Demander l’élévation | `ansible web01 -b -K -m ansible.builtin.command -a 'id -u'` |
