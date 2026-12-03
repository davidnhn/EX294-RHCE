# Fiche · Apache et unités systemd

| Besoin | Commande ou mot-clé |
| --- | --- |
| Voir les vhosts | `httpd -S` |
| Vérifier la syntaxe | `httpd -t` |
| Tester un vhost | `curl -H 'Host: app.ex294.test' http://127.0.0.1/` |
| Afficher une unité et ses logs | `systemctl cat ; journalctl -u` |

## Aide hors ligne et pièges

`ansible-doc -s ansible.builtin.uri ansible.builtin.systemd_service`, `man systemd.unit`, `man systemd.service`, `man httpd` et `man curl`. Un statut `active (exited)` convient à cette sonde oneshot.

## Révision active

1. Comment sélectionner un vhost sans changer le DNS ?
2. Qu’est-ce qu’un active (exited) dans ce scénario ?
3. Quelle différence entre `After` et `Requires` ?
4. Pourquoi relire les unités systemd et recharger Apache ?
5. Quelle lecture prouve le contenu réellement accessible ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
