# Fiche · Infrastructure multi-serveurs

| Besoin | Commande ou mot-clé |
| --- | --- |
| Voir les hôtes et l’ordre des tâches | `ansible-playbook --list-hosts ; --list-tasks` |
| Diagnostiquer un symptôme | `journalctl -u UNITE ; ss -ltn` |
| Vérifier les montages | `findmnt ; lvs ; exportfs -v` |
| Tester l’état après reboot | `systemctl is-enabled ; firewall-cmd --permanent` |

## Aide hors ligne et pièges

`ansible-doc ansible.builtin.import_playbook`, `ansible-playbook --help`, `man findmnt`, `man systemctl` et `man journalctl`. Un résultat HTTP combine cible, réseau, service et contenu. Localisez ces couches avant d’agir.

## Révision active

1. Pourquoi un ordre serveur NFS avant clients ?
2. Que prouve un deuxième passage complet ?
3. Pourquoi vérifier chaque alias du parc ?
4. Quelle différence entre reconstruire et redémarrer ?
5. Que faut-il pour activer le stockage ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
