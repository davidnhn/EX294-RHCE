# TP · Sauvegarde, restauration et planification

## Restaurer sous WSL sans installer de timer

Préparez `work=$(mktemp -d)`, `mkdir "$work/src" "$work/dest"` et `printf 'archive de pratique\n' > "$work/src/catalog.txt"`. Lancez deux fois `bash projects/17-backup-scheduling/solution/files/backup.sh "$work/src" "$work/dest"`. Attendez `UPDATED` puis `UNCHANGED`. Comparez indépendamment avec `tar -xOzf "$work/dest/catalog.tar.gz" catalog.txt | cmp - "$work/src/catalog.txt"`. Modifiez la source et contrôlez à nouveau le contenu.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez le jeu de données et un répertoire pour restaurer un témoin. Travaillez avec la trame dans une branche d’exercice.

1. Créez un répertoire root privé et un jeu de données. Construisez une archive temporaire avec tar et gzip et comparez-la à l’archive active avant publication.
2. Déclarez un créneau cron et une unité oneshot avec son timer. Faites converger `crond` et le timer vers un état actif et persistent.
3. Restaurez temporairement le membre sélectionné avec `tar -xOzf` ou un répertoire séparé. Comparez les sommes, puis attendez un déclenchement dans le journal.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/17-backup-scheduling/solution/site.yml
ansible-playbook projects/17-backup-scheduling/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
