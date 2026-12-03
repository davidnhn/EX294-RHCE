# Fiche inventaire

| Besoin | Commande |
| --- | --- |
| Vérifier le fichier actif | `ansible --version` |
| Lire la source des options | `ansible-config dump --only-changed` |
| Voir groupes ou variables | `ansible-inventory --graph`, `ansible-inventory --host web02` |
| Tester une sélection | `ansible 'managed:!webservers' --list-hosts` |
| Examiner Navigator | `ansible-navigator settings --effective -m stdout` |
| Découvrir des paramètres | `ansible-doc -s ansible.builtin.copy` |

## Aide hors ligne et pièges

`ansible-config dump --only-changed`, `ansible-inventory --help`, `ansible-doc -s ansible.builtin.ping` et `man ssh`. Les motifs contenant `&` doivent être protégés de l’interprétation du shell.

## Révision active

1. Que montre `ansible --version` sur la configuration ?
2. Quelle différence entre alias et `ansible_host` ?
3. Quel hôte reste pour `managed:&webservers:!web02` ?
4. Que vérifie le module `ping` ?
5. Pourquoi comparer INI et YAML séparément ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
