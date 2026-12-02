# Sauvegarde, restauration et planification

Une sauvegarde se valide en restaurant le contenu. Un job cron lance une commande selon un horaire. Un timer systemd lance une unité et expose son historique. `Persistent=true` permet de rattraper une occurrence d’un timer basé sur le calendrier. Le script donne un résultat déterministe pour un même contenu, verrouille sa publication et remplace l’archive par renommage atomique.

La solution met en service les deux formes de planification pour les comparer. `flock` sérialise les deux déclenchements. En exploitation, choisissez la planification dont le suivi et le contrat vous conviennent.

[Documentation système](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) · [Planification avec Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/collections/ansible/builtin/cron_module.html)
