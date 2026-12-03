# Fiche playbooks

| Action | Commande |
| --- | --- |
| Vérifier le chargement | `ansible-playbook site.yml --syntax-check` |
| Lire la cible | `ansible-playbook site.yml --list-hosts` |
| Réduire la portée | `ansible-playbook site.yml --limit web01` |
| Surcharger une variable | `ansible-playbook site.yml -e '{"lab_site_title":"Site de test"}'` |
| Tester la résolution SSH et Python | `ansible webservers -m ansible.builtin.ping` |
| Consulter une interface système | `man systemctl`, `man curl`, `rpm -q httpd` |
| Relire la documentation du module | `ansible-navigator doc ansible.builtin.service -m stdout` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.copy`, `ansible-doc -t filter ansible.builtin.type_debug` et `man stat`. Vérifiez la présence d’une clé séparément de sa valeur.

## Révision active

1. Quelles formes prennent la racine d’un playbook et les arguments d’un module ?
2. Que rendent `|` et `>-` pour alpha et beta ?
3. Comment distinguer une clé nulle d’une clé absente ?
4. Où le titre est-il rendu et le chemin examiné ?
5. Quelle preuve manque avec seulement `changed=0` ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
