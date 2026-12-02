# Exercices autonomes

## E1 · Valeur courante et valeur persistante

Appliquez temporairement une valeur différente avec sysctl sur web02. Rejouez le play et confirmez que la bonne valeur est active puis la même après reboot.

## E2 · Séparer activité et synchronisation

Fournissez une source NTP de laboratoire. Relevez `chronyc tracking`, `chronyc -n sources` et un état de synchronisation réelle lorsque la source est joignable.

## E3 · Variantes d’hôte

Attribuez un nom et un réglage différents par hôte. Passez les mêmes variables aux tests et expliquez quelle couche d’inventaire les contient.

Recherche hors ligne. Cherchez `sysctl_set` et `sysctl_file` puis consultez `man sysctl.d`, `man chronyd` et `man chronyc`.
