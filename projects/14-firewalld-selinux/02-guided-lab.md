# TP · Firewalld et SELinux

Depuis la racine du dépôt sur le contrôleur, préparez le port libre 18094, la zone internal et le chemin /srv/ex294-14. Travaillez avec la trame dans une branche d’exercice.

1. Vérifiez `getenforce`, la zone de l’interface privée et les ports écoutés. Déclarez le contenu du site sous `/srv` avec une règle `sefcontext`, puis appliquez le contexte.
2. Donnez au port libre le type `http_port_t`, ouvrez-le en permanent et immédiatement dans la zone privée et maintenez `httpd_can_network_connect` à off.
3. Lisez la page avec curl depuis control. Vérifiez la table de ports, la règle runtime et permanente puis les AVC récents avec `ausearch -m AVC -ts recent` si nécessaire.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/14-firewalld-selinux/solution/site.yml
ansible-playbook projects/14-firewalld-selinux/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
