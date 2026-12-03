# Topologie, images et snapshots

**Prérequis** — accès à l’hyperviseur, image du laboratoire et console de chaque VM.

**Objectifs** — cartographier les interfaces et prouver le chemin privé des trois cibles et le chemin par défaut.

- **HIGH** — cible, connectivité et identité avant toute écriture.
- **MEDIUM** — snapshots cohérents et inventaire des disques.
- **LOW** — choix du poste Windows, WSL ou Remote SSH.

## Suivre la demande du clavier à la cible

Le terminal de VS Code peut être affiché sur Windows et le processus Ansible résider sur `control`. Celui-ci lit ses fichiers locaux, résout l’alias `web01` en `192.168.56.11` et ouvre SSH. Le module lit ou modifie l’état sur `web01`. Pour accéder à un dépôt, la VM utilise sa propre route sortante. Une connectivité Windows vers `control` ne prouve donc ni `control → web01` ni `web01 → dépôts`.

Depuis la console de `control`, `ip route get 192.168.56.11` doit montrer l’interface privée et la source `192.168.56.10`. Comparez au résultat de `ip route show default`, qui doit désigner le chemin NAT attendu. Dans la route, `dev` désigne l’interface choisie et `src` l’adresse source. Une adresse d’inventaire correcte avec une interface privée inactive peut produire `unreachable`.

Les VM utilisent deux interfaces. Le réseau privé host-only transporte SSH entre Windows, `control` et les VM gérées. Le NAT sert à obtenir les paquets et images de conteneur. Un profil privé sans route par défaut laisse la route sortante au NAT. Le [schéma et les capacités](../../docs/architecture.md) donnent la répartition des rôles et des disques. [Réseaux VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)

Le marqueur associe une VM à un alias d’inventaire. Si deux alias ont été intervertis, une clé SSH peut toujours autoriser l’accès. Le marqueur détecte alors l’erreur de destination. La confiance SSH protège l’identité cryptographique du serveur. Comparez une empreinte affichée par la console avant de l’accepter à la première connexion.

Un snapshot capture des disques virtuels et l’état de configuration de la VM. Prenez-le lorsque les quatre VM sont arrêtées et conservez leurs noms en groupe. Gardez une copie séparée du clone et des notes, car un snapshot de `control` peut ramener le dépôt à une version antérieure. Préparez aussi les paquets et les images nécessaires avant un exercice hors ligne.
