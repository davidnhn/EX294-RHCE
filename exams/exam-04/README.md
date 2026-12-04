# Examen 04 · Portail d’assistance et secret

**Durée** 240 minutes. **Barème** 300 points.

## État initial

Restaurez 03-ready. Installez la collection `labops.training` depuis le tarball préparé au projet 20. L’opérateur crée un Vault ID train et les données de séance avec `bash exams/exam-04/setup/create-vault.sh`. Le fichier `.lab/exam04-vault.yml` est une entrée chiffrée, `.lab/exam04-proof.json` sert au correcteur. Conservez ces fichiers et le mot de passe pendant les rejeux.

## Énoncé

### 1 · Socle

Nommez les nœuds `ALIAS.help.ex294.test` et rendez chronyd actif au démarrage.

### 2 · Rôle réutilisable

Produisez `/var/lib/ex294-catalog/catalog.json` avec `environment` à `assistance` et `node` égal à l’alias sur les trois machines.

### 3 · Contenu local de collection

Installez la collection fournie et utilisez son rôle de notice. `/var/tmp/ex294-20-notice` doit contenir `Portail assistance EX294` et `/var/tmp/ex294-20-settings.ini` doit indiquer `source = collection` dans la section runtime.

### 4 · Vault

Utilisez la valeur `p21_secret` du Vault et fournissez-la dans `/etc/ex294-vault-proof`, suivie d’un seul retour ligne, root:root 0600. Préservez la confidentialité des traces, y compris avec --diff.

### 5 · HTTP et unité

Sur les deux web, le vhost `aide.ex294.test` retourne une page contenant `Projet 13 ALIAS` et `ex294-http-check.service` est actif et activé.

### 6 · Sécurité

Autorisez `http` dans internal au runtime et en permanent, et maintenez SELinux enforcing.

## Réussite

| Compétence | Critère | Points |
| --- | --- | ---: |
| 04-A | Identité et socle du portail | 40 |
| 04-B | Rôles et inventaire de services | 40 |
| 04-C | Collection locale et réglage livré | 40 |
| 04-D | Secret protégé et livré | 60 |
| 04-E | Vhost et unité de contrôle | 55 |
| 04-F | Filtrage réseau et contrôle d’accès | 40 |
| 04-G | Convergence et reconstruction | 25 |

Rendez le point d’entrée, le rôle, l’invocation de la collection fournie et l’entrée Vault chiffrée requise pour le rejeu. L’opérateur garde l’empreinte et le moyen d’ouverture séparés. Il vérifie la consommation de l’entrée Vault et la confidentialité du rapport et des sorties avec `--diff`. [Protocole](../../docs/grader.md) · [Restauration](reset/README.md)
