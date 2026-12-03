# TP · Utilisateurs, groupes et privilèges

## Prédire les groupes et les droits observés

Sur une VM préparée, relevez `getent group ex294support` et `id ex294ops` après le TP. Comparez `stat -c '%a %G' /srv/ex294-support` avec le groupe d’un fichier témoin créé par le compte de l’exercice dans ce dossier. Observez le répertoire, le fichier et une session neuve séparément.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez une clé publique contrôlée et, pour la variante, un hash chiffré. Travaillez avec la trame dans une branche d’exercice.

1. Vérifiez que l’UID 27312 et les noms d’exercice ne sont pas déjà réservés à d’autres données avec `getent passwd 27312`, `id ex294ops` et `getent group ex294support`.
2. Déclarez le compte et le groupe, ajoutez la clé publique puis créez le dossier `/srv/ex294-support` en 2770. Validez un fichier sudoers qui permet `id` uniquement.
3. Testez `id`, une création de fichier dans le dossier sous l’identité du groupe, puis `runuser -u ex294ops -- sudo -n /usr/bin/id -u` en root. Pour la variante mot de passe, fournissez `p12_password_hash` depuis un fichier Vault du projet 21.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/12-users-groups/solution/site.yml
ansible-playbook projects/12-users-groups/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
