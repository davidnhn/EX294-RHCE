# Correction et révision

## Construction S

À la racine de la copie, écrivez trois entrées `ansible.builtin.import_playbook` vers `projects/18-system-baseline/solution/site.yml`, `projects/14-firewalld-selinux/solution/site.yml` et `projects/16-nfs-network/solution/site.yml` dans cet ordre. Faites de même vers leurs trois `tests/verify.yml` dans `verify.yml`. Employez `bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 site.yml verify.yml`, puis le protocole de reboot du [projet 00](../../00-lab-environment/02-guided-lab.md) et rejouez `verify.yml`. Les preuves attendues sont celles des trois vérificateurs, indépendantes du récapitulatif d’application.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Les clients consomment un export qui doit exister et être accessible.
2. Avec la validation indépendante, l’état reste conforme à cibles et entrées égales et aucune écriture supplémentaire n’est annoncée.
3. Un succès sur un sous-ensemble ne dit rien des hôtes omis.
4. La reconstruction part d’un état propre. Le redémarrage mesure ce qui persiste après un premier déploiement.
5. La variante explicite et toutes les confirmations et vérifications propres au disque réservé.

[Revenir à la fiche](../06-cheatsheet.md)
