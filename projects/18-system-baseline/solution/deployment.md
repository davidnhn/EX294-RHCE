# Correction · Déployer un socle persistant avec deux profils

Le [corrigé](site.yml) accepte [les entrées du futur parc](vars/deployment.yml). L’expression conditionnelle choisit `15` ou `35` d’après `group_names`, puis `ansible.posix.sysctl` maintient la déclaration dans `/etc/sysctl.d/85-ex294.conf` et applique l’état réel avec `sysctl_set: true`. Le template du relevé contient exactement le nom et la valeur. Si une source NTP est fournie, une validation native précède la mise à jour du bloc et son handler.

```bash
p=projects/18-system-baseline
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/site.yml" "$p/tests/verify.yml" -e "@$p/solution/vars/deployment.yml"
```

Le résultat de `sysctl -n vm.swappiness` doit différer selon le groupe alors que le mode et le contrat du relevé sont identiques. Pour la variante temps, transmettez également `-e p18_ntp_server=ADRESSE_APPROUVEE` à la commande. Après convergence, relevez `chronyc -n sources` et la sélection réelle de cette source. Après redémarrage selon le protocole du laboratoire, rejouez le [contrôle](../tests/verify.yml) avec les mêmes entrées et relisez le résultat chrony.

[Revenir à l’énoncé](../07-deployment.md)
