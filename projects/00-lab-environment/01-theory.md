# Topologie, images et snapshots

Les VM utilisent deux interfaces. Le réseau privé host-only transporte SSH entre Windows, `control` et les VM gérées. Le NAT sert à obtenir les paquets et images de conteneur. Un profil privé sans route par défaut laisse la route sortante au NAT. Le [schéma et les capacités](../../docs/architecture.md) donnent la répartition des rôles et des disques. [Réseaux VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)

Le marqueur associe une VM à un alias d’inventaire. Si deux alias ont été intervertis, une clé SSH peut toujours autoriser l’accès. Le marqueur détecte alors l’erreur de destination. La confiance SSH protège l’identité cryptographique du serveur. Comparez une empreinte affichée par la console avant de l’accepter à la première connexion.

Un snapshot capture des disques virtuels et l’état de configuration de la VM. Prenez-le lorsque les quatre VM sont arrêtées et conservez leurs noms en groupe. Gardez une copie séparée du clone et des notes, car un snapshot de `control` peut ramener le dépôt à une version antérieure. Préparez aussi les paquets et les images nécessaires avant un exercice hors ligne.
