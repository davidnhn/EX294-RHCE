# Fiche · Firewalld et SELinux

| Besoin | Commande ou mot-clé |
| --- | --- |
| Zone de l’interface | `firewall-cmd --get-active-zones` |
| Labels de port | `semanage port -l -C` |
| Appliquer un contexte attendu | `restorecon -Rv /srv/ex294-14` |
| Diagnostiquer un refus | `ausearch -m AVC -ts recent` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.posix.firewalld community.general.sefcontext community.general.seport ansible.posix.seboolean`. Côté VM, `man firewall-cmd`, `man semanage-fcontext` et `man restorecon`. Gardez enforcing pendant le diagnostic.

## Révision active

1. Que prouve une règle avec `--permanent` ?
2. Pourquoi appeler restorecon après sefcontext ?
3. Quel outil confirme qu’un processus écoute ?
4. Pourquoi une requête depuis control est-elle utile ?
5. Que prouve le statut Enforcing ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
