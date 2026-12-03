# Déploiement D · Archiver à la demande et prouver la restauration

**Durée conseillée** — 35 min.

## Situation et prérequis

Un opérateur veut archiver le catalogue par lancement manuel. Il souhaite comparer ce parcours au script déjà planifié par cron et timer dans le projet. Partez d’un play vierge, puis vérifiez la recette sur un répertoire temporaire Linux ou sur la VM préparée.

## Entrées

Un fichier texte `catalog.txt`, un seul membre autorisé, une archive `catalog.tar.gz` propriétaire du contexte d’exercice et mode `0600`. La variante locale reçoit un chemin préparé par `mktemp -d`.

## Résultats à démontrer

Lancez l’archivage, restaurez le membre dans un flux de comparaison et exigez des octets identiques. Au second passage, le play donne `changed=0`. Modifiez le catalogue et prouvez la nouvelle archive. Comparez au déclenchement cron/timer du scénario d’origine sur la VM.

## Documentation hors ligne

`ansible-doc community.general.archive ansible.builtin.unarchive`, `man tar`, `man cmp` et `man systemd.timer`.

## Indices progressifs

- Un fichier compressé seul et un tar compressé à membre unique ont des formats différents.
- Comparez le contenu du membre avant de reconstruire. L’horodatage d’un conteneur peut varier même si les données sont identiques.

[Correction séparée](solution/deployment.md)
