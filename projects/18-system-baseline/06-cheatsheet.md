# Fiche · Socle système persistant

| Besoin | Commande ou mot-clé |
| --- | --- |
| Nom statique | `hostnamectl --static` |
| Source et état du temps | `chronyc sources -v ; chronyc tracking` |
| Valeur noyau | `sysctl -n vm.swappiness` |
| Fichier de variables persistantes | `/etc/sysctl.d/85-ex294.conf` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.hostname ansible.posix.sysctl ansible.builtin.systemd_service`, `man hostnamectl`, `man sysctl.d` et `man chronyc`. Une valeur du noyau et une entrée pour le boot doivent être vérifiées séparément.

## Révision active

1. L’alias Ansible devient-il le nom statique automatiquement ?
2. Que prouve un chronyd actif ?
3. Pourquoi deux lectures de swappiness ?
4. Quelle valeur est calculée si aucune source NTP n’est fournie ?
5. Qu’est-ce qu’un rejeu avec `changed=0` ne suffit pas à prouver ici ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
