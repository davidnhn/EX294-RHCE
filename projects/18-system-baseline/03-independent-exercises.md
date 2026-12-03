# Exercices autonomes

[Déploiement D · Déployer un socle persistant avec deux profils](07-deployment.md)

## S · Construire un contrôle de persistance du socle

Au départ d’un play vide sur une VM préparée, mesurez le nom statique, `vm.swappiness=20` côté noyau et dans le fichier, le mode `0640` du relevé et le service chronyd. Exécutez le même contrôle après le reboot autorisé du TP. Le play doit garder `changed=0`.

1. Utilisez deux lectures pour sysctl et deux pour chronyd si la synchronisation est exigée.
2. Comparez le nom lu à l’alias transformé et le mode avec la même notation.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Valeur courante et valeur persistante

Appliquez temporairement une valeur différente avec sysctl sur web02. Rejouez le play et confirmez que la bonne valeur est active puis la même après reboot.

## E2 · Séparer activité et synchronisation

Fournissez une source NTP de laboratoire. Relevez `chronyc tracking`, `chronyc -n sources` et un état de synchronisation réelle lorsque la source est joignable.

## E3 · Variantes d’hôte

Attribuez un nom et un réglage différents par hôte. Passez les mêmes variables aux tests et expliquez quelle couche d’inventaire les contient.

Recherche hors ligne. Cherchez `sysctl_set` et `sysctl_file` puis consultez `man sysctl.d`, `man chronyd` et `man chronyc`.
