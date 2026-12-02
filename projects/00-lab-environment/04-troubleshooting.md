# Incidents d’environnement

| Symptôme | Vérification | Correction |
| --- | --- | --- |
| SSH expire alors que le NAT fonctionne | Comparer les MAC côté console et les réseaux host-only côté VirtualBox | Rattacher la carte privée au même réseau sur les VM et activer le profil prévu |
| Le dépôt devient inaccessible après ajout du réseau privé | Lire `ip route` et `nmcli connection show ex294-private` | Laisser la route par défaut et la résolution sortante au profil NAT |
| Le marqueur est correct sur la mauvaise adresse | Comparer inventaire, `hostnamectl` et empreinte de console | Corriger l’adresse de l’alias dans les deux inventaires |
| Une clé d’hôte change après réinstallation | Comparer l’empreinte par console et vérifier le nom de VM | Une fois l’identité vérifiée, retirer l’ancienne entrée avec `ssh-keygen -R adresse`, puis accepter la nouvelle empreinte confirmée |
| La liste des disques a changé après restauration | Comparer taille, série, ports et arbre du disque monté | Refaire le relevé des disques avant tout exercice de partitionnement |
