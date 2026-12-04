# Examen 01 · Fondamentaux d’un atelier

**Durée** 90 minutes. **Barème** 300 points.

## État initial

Restaurez 03-ready. Les trois VM sont joignables sous automation. Le dossier `/var/tmp/ex294-exam01` est absent. Le dépôt approuvé fournit `tree` et `httpd`. Validez d’abord `ansible managed --list-hosts` et `ansible managed -m ansible.builtin.ping`.

## Énoncé

### 1 · Inventaire

Construisez un inventaire statique assurant l’accès aux trois alias (`web01`, `web02`, `infra01`) et séparant les deux web d’infra01. Sur chaque hôte, écrivez son alias exact dans `/var/tmp/ex294-exam01/inventory-id`.

### 2 · Variables et sélection

Sur tous les hôtes, rendez `/var/tmp/ex294-exam01/profile`. Les serveurs web attendent `profile=front`, infra01 attend `profile=infra`.

### 3 · Déploiement de fichier

Sur les deux web seulement, fournissez `/var/tmp/ex294-exam01/launch.txt`, root:root et 0644. Sa ligne est `Atelier EX294 ALIAS` où ALIAS vaut le nom d’inventaire.

### 4 · Catalogue d’atelier

Sur infra01, écrivez la liste des alias web triés dans `/var/tmp/ex294-exam01/targets`, un alias par ligne. Le résultat doit dériver des groupes d’inventaire.

### 5 · Paquet

Installez `tree` sur infra01 depuis un dépôt configuré.

### 6 · Service accessible

Installez et activez Apache sur les deux web. La ressource `/ex294-exam01.txt` répond en HTTP local avec `Atelier EX294 ALIAS`. Démontrez le lancement du playbook également avec Navigator.

## Réussite

| Compétence | Critère | Points |
| --- | --- | ---: |
| 01-A | Inventaire et identité des trois nœuds | 50 |
| 01-B | Variables et conditions de groupe | 50 |
| 01-C | Diffusion de fichier avec attributs | 50 |
| 01-D | Catalogue des cibles et rendu dérivé des groupes | 40 |
| 01-E | Paquet distribué et dépôt approuvé | 35 |
| 01-F | Service web actif, persistant et accessible | 50 |
| 01-G | Convergence et reconstruction | 25 |

Rendez le point d’entrée, son inventaire statique et les ressources de rendu nécessaires au rejeu. Le correcteur observe l’état des trois VM. L’opérateur vérifie aussi l’inventaire rendu, l’utilisation de Navigator, le dépôt et l’origine des alias du catalogue. [Protocole](../../docs/grader.md) · [Restauration](reset/README.md)
