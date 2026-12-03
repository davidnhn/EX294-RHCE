# Fiche · Galaxy, collections et rôles système RHEL

| Besoin | Commande ou mot-clé |
| --- | --- |
| Construire un tarball local | `ansible-galaxy collection build CHEMIN` |
| Installer depuis un artefact | `ansible-galaxy collection install ./namespace-name-version.tar.gz` |
| Lire le contenu disponible | `ansible-galaxy collection list ; ansible-doc -t role` |
| Trouver la doc du RPM | `rpm -ql rhel-system-roles` |

## Aide hors ligne et pièges

`ansible-galaxy collection build --help`, `ansible-galaxy collection install --help`, `ansible-doc -t module community.general.ini_file`, `ansible-doc -t filter --list`, `man rpm`. Pour un rôle système, lisez aussi la documentation livrée par le RPM.

## Révision active

1. Quelle différence entre rôle et module ?
2. Que désigne `labops.training.notice` ?
3. Que prouve `collection list` ?
4. Pourquoi installer dans un dossier temporaire ?
5. Comment confirmer qu’un rôle de temps fonctionne ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
