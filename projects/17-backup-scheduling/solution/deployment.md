# Correction · Archiver à la demande et prouver la restauration

Le [module d’archivage](tasks/archive.yml) lit d’abord l’empreinte du membre actuel. Le module `archive` est appelé seulement si le membre manque, est invalide ou contient d’autres octets. `force_archive: true` produit un tar compressé à membre unique. Une cible provisoire évite de publier une archive partiellement construite. La copie finale se fait sur la cible puis le provisoire est retiré. La lecture déclarée sans changement ne publie rien.

```bash
p=projects/17-backup-scheduling
work=$(mktemp -d)
printf 'Catalogue de test\n\n' > "$work/catalog.txt"
ansible-playbook -i localhost, "$p/micro-labs/archive.yml" -e "p17_archive_dir=$work"
ansible-playbook -i localhost, "$p/micro-labs/archive.yml" -e "p17_archive_dir=$work"
tar -tzf "$work/catalog.tar.gz"
tar -xOzf "$work/catalog.tar.gz" catalog.txt | cmp - "$work/catalog.txt"
printf 'Catalogue mis à jour\n' > "$work/catalog.txt"
ansible-playbook -i localhost, "$p/micro-labs/archive.yml" -e "p17_archive_dir=$work"
tar -xOzf "$work/catalog.tar.gz" catalog.txt | cmp - "$work/catalog.txt"
bash scripts/check-convergence.sh --expect-hosts infra01 "$p/solution/archive.yml" "$p/tests/archive.yml"
```

Sur la VM, le [play de correction](archive.yml) utilise `/var/lib/ex294-17-l3` et le [vérificateur](../tests/archive.yml) lit le membre avec tar avant de comparer son empreinte. Pour la comparaison planifiée, appliquez le [scénario de base](site.yml), vérifiez-le avec [son contrôle](../tests/verify.yml), observez la tâche cron sous `/etc/cron.d` et la prochaine échéance avec `systemctl list-timers ex294-backup.timer`. L’archive seule ne prouve pas qu’une échéance a déclenché l’unité, le journal de service en donne la trace.

| État observé | Action |
| --- | --- |
| Archive absente, gzip tronqué ou en-tête invalide | Reconstruire depuis le fichier source. Le lecteur va jusqu’à la fin du flux gzip pour détecter un `EOFError`, même si le tar a déjà fourni son membre. |
| Membre supplémentaire, mauvais nom ou membre symbolique | Reconstruire depuis la source sans extraire les membres non conformes. |
| Archive valide et lisible, mode `0644` | Appliquer `0600` et conserver les octets. |
| Source absente ou irrégulière, destination spéciale ou liée, accès refusé | Échouer avant la publication. Diagnostiquer les chemins et les droits. |

[Revenir à l’énoncé](../07-deployment.md)
