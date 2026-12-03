# Correction et révision

## Construction S

Sur chaque console, rapprochez `hostnamectl --static`, `cat /etc/ex294-lab-id`, `ip -br address`, `ip route show default` et `lsblk -o NAME,TYPE,SIZE,MOUNTPOINTS` du tableau [architecture](../../../docs/architecture.md). Depuis `control`, appliquez `ip route get` aux trois IP privées et comparez la clé d’hôte à l’empreinte de console avant `ssh labadmin@192.168.56.11 hostname` et ses équivalents .12/.13. Consignez les noms de snapshots dans l’hyperviseur. Une restauration doit faire retrouver les marqueurs et les routes attendus.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le processus Ansible lancé sur control ouvre la connexion vers la cible.
2. `ip route get ADRESSE_PRIVÉE` avec le `dev` et la `src` attendus.
3. Il associe l’alias à la VM autorisée par le scénario, en complément de la confiance SSH.
4. L’état du disque de control, y compris une ancienne version du clone.
5. Pour relever l’empreinte et diagnostiquer ou récupérer une VM dont le réseau ne fonctionne plus.

[Revenir à la fiche](../06-cheatsheet.md)
