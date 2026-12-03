# Fiche · Ansible Vault et protection des traces

| Besoin | Commande ou mot-clé |
| --- | --- |
| Créer et modifier | `ansible-vault create ; ansible-vault edit` |
| Lire ou chiffrer une chaîne | `ansible-vault view ; ansible-vault encrypt_string` |
| Changer la clé de chiffrement | `ansible-vault rekey` |
| Protéger l’exécution | `no_log: true ; diff: false` |

## Aide hors ligne et pièges

`ansible-vault --help` et `ansible-vault encrypt_string --help`, `ansible-doc -t keyword no_log diff` et `man chmod`. Une valeur chiffrée à la source peut être présente en clair dans le consommateur.

## Révision active

1. Quelle différence entre chiffrer le fichier et chiffrer une clé ?
2. Où a lieu le déchiffrement de la variable ?
3. Que protège `no_log` ?
4. Pourquoi un rekey peut-il produire `changed=0` ?
5. Pourquoi ajouter le saut de ligne avant le hash ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
