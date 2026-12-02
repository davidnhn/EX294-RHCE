# Fiche inventaire

| Besoin | Commande |
| --- | --- |
| Vérifier le fichier actif | `ansible --version` |
| Lire la source des options | `ansible-config dump --only-changed` |
| Voir groupes ou variables | `ansible-inventory --graph`, `ansible-inventory --host web02` |
| Tester une sélection | `ansible 'managed:!webservers' --list-hosts` |
| Examiner Navigator | `ansible-navigator settings --effective -m stdout` |
| Découvrir des paramètres | `ansible-doc -s ansible.builtin.copy` |
