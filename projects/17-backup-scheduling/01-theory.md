# Sauvegarde, restauration et planification

**Prérequis** — projets 04 et 08, Bash, archive tar et lecture systemd.

**Objectifs** — prouver qu’une archive se restaure, que le rejeu préserve ses octets et que la planification déclenche la bonne unité.

- **HIGH** — archive/restauration et planification.
- **MEDIUM** — verrou, publication et déterminisme.
- **LOW** — différences de suivi cron et timer.

## Démontrer la restauration avant d’activer l’horaire

`tar -tzf catalog.tar.gz` liste les membres. `tar -xOzf catalog.tar.gz catalog.txt` écrit seulement leur contenu sur stdout, que `cmp` peut comparer à la source. L’existence de l’archive ne suffit pas à prouver la restauration. Le script fixe noms, horodatage et propriétaire archivés. `gzip -n` omet nom et date propres à l’en-tête gzip. À contenu inchangé, le script compare les octets et renvoie la chaîne `UNCHANGED`. Le play déclare `changed` seulement pour `UPDATED`. Le verrou sérialise les exécutions et la publication renomme un temporaire sur le même système de fichiers.

Sur la VM, `ansible.builtin.cron` gère une entrée identifiée par son nom et `systemd_service` active le timer et le démon cron. `systemd-analyze calendar` lit le calendrier. `systemctl list-timers` prouve la programmation runtime et `journalctl -u ex294-backup.service` le lancement effectif. Un timer actif peut n’avoir encore produit aucune archive.

Une sauvegarde se valide en restaurant le contenu. Un job cron lance une commande selon un horaire. Un timer systemd lance une unité et expose son historique. `Persistent=true` permet de rattraper une occurrence d’un timer basé sur le calendrier. Le script donne un résultat déterministe pour un même contenu, verrouille sa publication et remplace l’archive par renommage atomique.

La solution met en service les deux formes de planification pour les comparer. `flock` sérialise les deux déclenchements. En exploitation, choisissez la planification dont le suivi et le contrat vous conviennent.

[Documentation système](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) · [Planification avec Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/collections/ansible/builtin/cron_module.html)
