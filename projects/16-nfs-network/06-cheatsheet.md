# Fiche · NFS, réseau et autofs

| Besoin | Commande ou mot-clé |
| --- | --- |
| Lire les exports effectifs | `exportfs -v` |
| Tester résolution et route | `getent ahostsv4 nfs.ex294.test ; ip route get ADRESSE` |
| Observer fstab et état réel | `findmnt --fstab ; findmnt` |
| Lire les logs autofs | `journalctl -u autofs` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.posix.mount ansible.builtin.systemd_service`, `man exports`, `man exportfs`, `man nfs`, `man autofs` et `man findmnt`. Lisez l’export chargé et les options client séparément.

## Révision active

1. Pourquoi un client ro peut-il cacher un export rw ?
2. Quel effet mesure l’appel à la clé autofs ?
3. Quel est le type d’une entrée après `map('extract', ...)` ?
4. Que signifie `_netdev` dans ce scénario ?
5. Quelle preuve de boot est prévue ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
