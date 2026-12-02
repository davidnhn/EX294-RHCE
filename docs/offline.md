# Travailler avec la documentation locale

Avant de couper le réseau NAT, installez les outils, mettez en cache les paquets nécessaires aux TP et téléchargez les collections ou images dont vous avez les droits. Pour les exercices de base, gardez le réseau privé entre les VM et la connexion de VS Code à `control`.

| Besoin | Recherche locale |
| --- | --- |
| Trouver un module par domaine | `ansible-doc -l \| grep -E 'dnf\|package'` |
| Copier la structure d’appel | `ansible-doc -s ansible.builtin.dnf` |
| Lire exigences et retours du module | `ansible-doc ansible.builtin.dnf` |
| Trouver un mot-clé de play | `ansible-doc -t keyword become` |
| Lire avec le runtime de Navigator | `ansible-navigator doc ansible.builtin.copy -m stdout` |
| Vérifier le contenu installé | `ansible-galaxy collection list` |
| Repérer les exemples d’un rôle système | `rpm -ql rhel-system-roles \| grep /usr/share/doc` |
| Trouver le bon manuel ou document | `man -k mount`, `man 5 fstab`, `info coreutils`, `ls /usr/share/doc` |

Lorsque la tâche échoue, relevez d’abord l’hôte, le nom de la tâche et son message. Consultez ensuite les sections REQUIREMENTS, OPTIONS et RETURN VALUES. Dupliquez le cas en réduisant à un seul hôte et à une seule tâche. Après correction, rejouez avec la cible complète.

Exercice hors ligne. Trouvez un module qui copie du texte sans fichier source, fixe le mode à `0644` et peut valider un fichier avant remplacement. Notez le FQCN, les paramètres, la signification du chemin temporaire dans la commande de validation et le résultat retourné par un second passage.
