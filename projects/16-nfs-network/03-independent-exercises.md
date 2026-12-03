# Exercices autonomes

[Déploiement D · Construire un serveur NFS et deux clients en lecture seule](07-deployment.md)

## S · Construire une preuve serveur/client en deux plays

Écrivez depuis un fichier vide un contrôle en lecture des trois VM. Sur `infra01`, démontrez l’export `/srv/ex294-share16`, ses deux clients, `ro` et `root_squash`. Sur les web, prouvez la source montée, `ro`, le contenu et l’état d’autofs. La réussite exige les deux côtés avec `changed=0`.

1. Relevez d’abord la configuration réellement chargée, côté serveur.
2. Testez ensuite le montage et le contenu. Déclenchez autofs avant la mesure de la clé.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Tester IPv4 et IPv6

Sur une séance à part, ajoutez des IPv6 privées statiques par console selon le projet 01. Vérifiez le trajet entre deux clients avec ip -6 et ping -6. Gardez les adresses d’inventaire stables.

## E2 · Comparer les montages

Attendez le délai autofs sans accéder au point, confirmez sa disparition et relisez le catalogue. Le montage fixe doit rester actif.

## E3 · Isoler une erreur

Sur un clone de configuration, faussez la résolution du nom ou utilisez un client non autorisé. Comparez getent, la route, exportfs -v et les erreurs de montage.

Recherche hors ligne. Lisez `man exports`, `man nfs`, `man auto.master`, puis les états de `ansible.posix.mount` avec ansible-doc.
