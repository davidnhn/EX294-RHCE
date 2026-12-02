# Fiche · Variables, facts et résultats

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les variables d’un hôte | `ansible-inventory --host web02` |
| Voir les facts réseau | `ansible web01 -m ansible.builtin.setup -a 'filter=ansible_default_ipv4'` |
| Contrôler un résultat | `result.rc == 0` |
| Introspecter les données | `type_debug, dict2items, join` |
