# Fiche · Paquets, dépôts et signatures

| Besoin | Commande ou mot-clé |
| --- | --- |
| Interroger les RPM | `rpm -q` |
| Vérifier la signature | `rpmkeys --checksig --verbose` |
| Gérer une clé | `ansible.builtin.rpm_key` |
| Configurer et employer un dépôt | `ansible.builtin.yum_repository ; ansible.builtin.dnf` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.dnf ansible.builtin.yum_repository ansible.builtin.rpm_key`, `man dnf`, `man rpm` et `man rpmkeys`. Une définition `file://` est évaluée sur la cible.

## Révision active

1. Que prouve `rpm -q` ?
2. Quel rapport entre `gpgcheck` et `repo_gpgcheck` ?
3. Pourquoi isoler les dépôts pendant la transaction ?
4. Que produit le suffixe vide ?
5. Pourquoi le rejeu peut-il donner zéro après l’installation ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
