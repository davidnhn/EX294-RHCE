# Déploiement D · Déployer un socle persistant avec deux profils

**Durée conseillée** — 35 min.

## Situation et prérequis

Sur les trois VM `03-ready`, le socle doit rendre visible le rôle des nœuds par une valeur runtime distincte. Construisez un play depuis un fichier vide.

## Entrées

Nom statique `<alias>.atelier.ex294.test`. `vm.swappiness=15` sur le groupe web et `35` sur l’infrastructure. Chronyd actif et activé. Si la séance dispose d’une source approuvée, utilisez-la comme entrée explicite. Fichier de référence privé `/etc/ex294-baseline` en `0640`.

## Résultats à démontrer

Vérifiez le nom réel, la valeur du noyau et du fichier sysctl, l’activité et l’activation du service et les octets du relevé. Obtenez zéro changement au rejeu. Comparez la source de temps sélectionnée si demandée et reproduisez le contrôle après le reboot.

## Documentation hors ligne

`ansible-doc ansible.builtin.hostname ansible.posix.sysctl ansible.builtin.systemd_service`, `man sysctl.d` et `man chronyc`.

## Indices progressifs

- Le groupe choisit la valeur côté contrôleur. Vérifiez ensuite deux états indépendants sur la VM.
- L’activation de chronyd ne suffit pas à démontrer sa synchronisation avec une source particulière.

[Correction séparée](solution/deployment.md)
