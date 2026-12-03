# TP · Socle système persistant

## Comparer le fichier persistant et la valeur courante

Sur une VM du TP, lisez `hostnamectl --static`, `sysctl -n vm.swappiness`, le fichier `85-ex294.conf` et le mode de `/etc/ex294-baseline`. Prédisez ce qu’un fichier correct avec un noyau encore à l’ancienne valeur donnerait au contrôle. Vérifiez aussi l’état chronyd et, si une source est prévue, son état de synchronisation.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez la valeur de swappiness et la source de temps prévue. Travaillez avec la trame dans une branche d’exercice.

1. Déduisez le nom de l’alias, validez sa forme et comparez `hostnamectl --static` à la valeur de l’inventaire.
2. Démarrez chronyd. Si une source est fournie, créez un bloc validé dans sa configuration. Vérifiez la source joignable avec `chronyc sources -v`.
3. Appliquez vm.swappiness dans un fichier de projet et dans le noyau courant. Vérifiez le mode du fichier `/etc/ex294-baseline`, puis relancez les contrôles après un reboot.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/18-system-baseline/solution/site.yml
ansible-playbook projects/18-system-baseline/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
