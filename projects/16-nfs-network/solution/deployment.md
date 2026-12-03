# Correction · Construire un serveur NFS et deux clients en lecture seule

Le [corrigé complet](site.yml) contient les deux plays et le [fichier d’entrées](vars/deployment.yml) définit le nom de cette variante. Le serveur lit le template rendu à partir des adresses. L’ordre utile est le suivant.

```mermaid
flowchart LR
    I["Inventaire des adresses web"] --> E["Export sur infra01"]
    E --> F["Montage NFS dans fstab"]
    E --> A["Carte autofs du client"]
    F --> V["Lecture et vérification côté web"]
    A --> V
```

`groups['webservers']` fournit la liste d’alias. `map('extract', hostvars, 'ansible_host')` en extrait les chaînes d’adresses et `list` les matérialise. Les deux montages demandent `ro`, et le serveur fixe indépendamment `ro,root_squash`. Les données du client ne servent pas à conclure à la politique serveur.

```bash
p=projects/16-nfs-network
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/site.yml" "$p/tests/verify.yml" -e "@$p/solution/vars/deployment.yml"
```

Sur la console serveur, relevez `sudo exportfs -v`. Sur chaque web, lisez le catalogue fixe et le catalogue sous autofs puis relevez `findmnt`. Relancez le [contrôle](../tests/verify.yml) après un reboot de client. Les fixtures locales de `python3 -m unittest discover -s projects/16-nfs-network/tests` doivent rejeter notamment un export serveur rw, même lorsque le client a choisi ro.

[Revenir à l’énoncé](../07-deployment.md)
