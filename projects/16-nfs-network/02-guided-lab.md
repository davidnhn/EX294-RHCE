# TP · NFS, réseau et autofs

## Lire le même catalogue par deux chemins

Après déploiement, commencez sur le serveur avec `exportfs -v`, puis relevez route et options du montage fixe sur `web01`. Consultez `findmnt` avant l’accès autofs. Lisez `catalog.txt` par le chemin à la demande du TP puis relisez `findmnt`. Comparez les octets au catalogue vu sur NFS fixe. Sous WSL, les [fixtures](tests/test_verify_exports.py) permettent d’observer le rejet d’un export serveur rw.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez le service NFS sur infra01 et le groupe web comme clients. Travaillez avec la trame dans une branche d’exercice.

1. Identifiez le trajet depuis web01 avec `ip route get 192.168.56.13`. Créez l’export à cet endroit, limitez les clients et autorisez le service nfs dans la zone privée.
2. Configurez la résolution du nom du serveur puis montez le chemin `/mnt/ex294-nfs`. Vérifiez fstab et les options runtime.
3. Déclarez une carte maîtresse et une clé `catalog` pour le même export. Lisez le fichier par les deux montages et contrôlez findmnt. Redémarrez un client et recommencez.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/16-nfs-network/solution/site.yml
ansible-playbook projects/16-nfs-network/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.

Sur infra01, `sudo exportfs -s` doit indiquer uniquement les adresses exactes des deux clients pour `/srv/ex294-share16`, avec `ro` et `root_squash`. Le vérificateur refuse aussi les exports ancêtres ou sous-répertoires qui recouvrent le partage de l’exercice. Sur les clients, les options du montage et l’état actif et activé d’autofs sont vérifiés séparément. Un client monté en `ro` peut masquer un serveur configuré en `rw`.
