# Déploiement D · Construire un serveur NFS et deux clients en lecture seule

**Durée conseillée** — 45 min.

## Situation et prérequis

Sur le parc `03-ready`, le groupe web consulte un catalogue fourni par `infra01`. Créez depuis un point d’entrée vide deux plays séparés, un serveur et un client. La résolution du nom et l’interface privée doivent être opérationnelles.

## Entrées

Export `/srv/ex294-share16`, nom `catalogue-nfs.ex294.test`, les deux adresses des web issues de l’inventaire et le texte `Catalogue NFS EX294`. Utilisez `/mnt/ex294-nfs` pour le montage fixe et `/srv/ex294-automount/catalog` pour le montage à la demande.

## Résultats à démontrer

Sur le serveur, prouvez les seuls clients autorisés, `ro` et `root_squash` dans les exports chargés. Pour chaque web, lisez le même texte par les deux chemins, puis démontrez fstab, options runtime et autofs actif et activé. Rejouez avec les mêmes entrées et contrôlez les clients après un redémarrage.

## Documentation hors ligne

`ansible-doc ansible.posix.mount ansible.builtin.systemd_service ansible.builtin.template`, `man exports`, `man exportfs` et `man autofs`.

## Indices progressifs

- Déployez d’abord l’export avant de configurer sa consommation. Calculez la liste des IP avant de rendre le serveur.
- Contrôlez l’export indépendamment du montage du client. Lisez la clé autofs avant d’inspecter son montage.

[Correction séparée](solution/deployment.md)
