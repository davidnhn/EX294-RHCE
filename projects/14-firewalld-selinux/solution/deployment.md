# Correction · Publier un service et prouver le refus sur l’autre nœud

Le [play du projet](site.yml) maintient Apache identique sur les deux cibles et prend `enabled` ou `disabled` dans [les entrées](vars/deployment.yml). La modification de la règle utilise `permanent: true` et `immediate: true`. `sefcontext` enregistre la règle de chemin, `restorecon` applique le contexte et `seport` règle le type du port. Sur chaque console, vérifiez que l’interface privée appartient bien à la zone `internal` avec `firewall-cmd --get-active-zones`.

```bash
p=projects/14-firewalld-selinux
bash scripts/check-convergence.sh --expect-hosts web01,web02 "$p/solution/site.yml" "$p/tests/deployment.yml" -e "@$p/solution/vars/deployment.yml"
```

Le [nouveau vérificateur](../tests/deployment.yml) croise la réponse locale, les règles `--query-port` en mémoire et au boot, le type de port, le mode et le contexte. Depuis `control`, utilisez `curl --noproxy '*' -fsS --max-time 3 http://192.168.56.11:18094/`, puis la même commande vers `.12`. Le premier retourne le texte de web01 et le second échoue à établir la connexion. Si une réponse HTTP revient sur web02, inspectez la zone active et ses autres règles avant de conclure. Après reboot, relancez le vérificateur avec les mêmes cibles.

[Revenir à l’énoncé](../07-deployment.md)
