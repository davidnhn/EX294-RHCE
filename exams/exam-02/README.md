# Examen 02 · Administration Linux d’un service

**Durée** 150 minutes. **Barème** 300 points.

## État initial

Restaurez 03-ready. Les groupes d’exercice et le fichier de politique n’existent pas. Les RPM httpd, firewalld, python3-firewall, cronie et tar sont accessibles. Les VM web relient le contrôleur par la zone internal. SELinux est enforcing.

## Énoncé

### 1 · Identités

Sur les trois VM, créez `ex294exam02` avec UID 27402 et rattachez-le au groupe `ex294svc02`.

### 2 · Permissions

Rendez `/srv/ex294-exam02` appartenant à root:ex294svc02 en 2770. Créez `/etc/ex294-exam02.conf` root:root en 0644, avec les deux lignes `tier=ops` puis `managed=true`.

### 3 · Publication HTTP

Sur les web, Apache est actif et activé au boot. Le chemin `/ex294-exam02.txt` retourne exactement `Exploitation EX294`.

### 4 · Pare-feu

Autorisez `http` dans internal, en mémoire et de façon permanente. Conservez SELinux enforcing.

### 5 · Archives

Sur infra01, générez `/var/lib/ex294-17/archive/catalog.tar.gz` avec un membre `catalog.txt` qui contient `Catalogue exploitation EX294`. La racine `/var/lib/ex294-17` est privée (0700 root).

### 6 · Planification

Sur infra01, activez et démarrez `ex294-backup.timer` et crond. Définissez `/etc/cron.d/ex294-17-catalog` pour déclencher `/usr/local/bin/ex294-backup` toutes les cinq minutes sous root. Le timer doit exécuter une sauvegarde exploitable.

## Réussite

| Compétence | Critère | Points |
| --- | --- | ---: |
| 02-A | Identité et UID dédiés | 50 |
| 02-B | Dossier de groupe et fichier géré | 50 |
| 02-C | Exploitation Apache | 45 |
| 02-D | Filtrage réseau et SELinux | 50 |
| 02-E | Archive exploitable | 40 |
| 02-F | Planification persistante | 40 |
| 02-G | Convergence et reconstruction | 25 |

Rendez le playbook et ses ressources. L’opérateur vérifie la zone du trajet privé, l’état d’Apache, puis une sauvegarde issue du timer sur une copie d’exercice. L’archive doit s’ouvrir et comporter le seul membre annoncé. [Protocole](../../docs/grader.md) · [Restauration](reset/README.md)
