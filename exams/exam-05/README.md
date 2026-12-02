# Examen 05 · Dépannage d’un parc installé

**Durée** 240 minutes. **Barème** 300 points.

## État initial

L’opérateur restaure 03-ready puis applique `ansible-playbook exams/exam-05/setup/seed.yml`. Le playbook opérateur crée l’état initial et introduit des écarts sur les seules VM du laboratoire. Prenez un snapshot nommé `exam05-broken`. Le candidat reçoit l’inventaire et les symptômes ci-dessous. Le disque d’exercice reste intact.

## Énoncé

### 1 · HTTP dégradé

Remettez en service HTTP sur 18094 et les deux web. La page affiche `Projet 14 ALIAS`. Servez le contenu de `/srv/ex294-14/index.html` avec le type httpd_sys_content_t, SELinux enforcing et le port dans internal au runtime et en permanent.

### 2 · NFS intermittent

Les deux clients doivent résoudre `nfs.ex294.test` et lire `catalog.txt` via `/mnt/ex294-nfs` et `/srv/ex294-automount/catalog`. Le montage fixe est déclaré et persiste après reboot.

### 3 · Archive désynchronisée

Sur infra01, l’archive `/var/lib/ex294-17/archive/catalog.tar.gz` doit contenir le membre `catalog.txt` mis à jour avec `Catalogue incident corrigé`. Rétablissez le timer `ex294-backup.timer` et la tâche cron nommée `ex294-17 catalog`, toutes les cinq minutes.

### 4 · Accès d’exploitation

Sur infra01, `ex294ops` peut exécuter `sudo -n /usr/bin/id -u` et obtenir `0`, via le groupe d’exercice. `/srv/ex294-support` doit rester root:ex294support 2770.

### 5 · État du socle

Sur tous les nœuds, réappliquez `vm.swappiness=20` et assurez l’état actif et activé de chronyd après reboot. Gardez une trace du diagnostic de chaque écart.

## Réussite

| Compétence | Critère | Points |
| --- | --- | ---: |
| 05-A | Accès HTTP restauré sur le port dédié | 55 |
| 05-B | Règles et étiquettes persistantes | 55 |
| 05-C | Résolution et accès NFS restaurés | 60 |
| 05-D | Sauvegarde restaurable et planifiée | 55 |
| 05-E | Délégation ciblée rétablie | 45 |
| 05-F | Socle cohérent après redémarrage | 30 |

Vérifiez depuis control avec `python3 exams/grade.py 05`. Conservez les preuves avant et après redémarrage puis après rejeu sur une base restaurée. [Protocole](../README.md) · [Restauration](reset/README.md).
