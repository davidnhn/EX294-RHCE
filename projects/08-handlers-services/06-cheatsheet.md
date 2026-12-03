# Fiche · Handlers et services

| Besoin | Commande ou mot-clé |
| --- | --- |
| Notifier un sujet | `notify` |
| Réagir à un sujet | `listen` |
| Traiter les notifications en attente | `ansible.builtin.meta: flush_handlers` |
| Valider et lire | `httpd -t ; curl -I http://127.0.0.1/` |

## Aide hors ligne et pièges

`ansible-doc -t keyword notify listen handlers`, `ansible-doc ansible.builtin.meta`, `ansible-doc -s ansible.builtin.systemd_service` et `man systemctl`. Vérifiez quand la réponse doit refléter l’action différée.

## Révision active

1. Pourquoi deux notifications identiques donnent-elles une action ?
2. Pourquoi garder `started` dans les tâches ?
3. Qu’est-ce qui rend `flush_handlers` utile avant `uri` ?
4. Où ont lieu la déduplication et le rechargement ?
5. Que comparer sur le rejeu ?

[Réponses séparées](solution/revision.md#réponses-de-révision)
