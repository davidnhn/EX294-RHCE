# Préparer l’incident Sillage

Vérifiez `03-ready` sur le réseau privé et l’absence de route externe de l’exercice. Préparez le venv, les collections, les paquets des scénarios HTTP/NFS et la version RHEL du RPM `rhel-system-roles` sur le contrôleur. Vérifiez le FQCN et le README de la version installée avant la séance. Si le RPM n’est pas disponible, la preuve opérateur du rôle système reste `BLOCKED`.

L’opérateur vérifie les trois marqueurs avant d’appliquer sa préparation. Le seed s’exécute uniquement sur les trois VM jetables. Il déplace une permission HTTP entre zones dans ce périmètre, interdit le montage de l’ancien chemin au boot et ne modifie aucun périphérique bloc.

```bash
ansible-playbook -i inventories/lab/hosts.yml exams/exam-08/setup/seed.yml \
    -e sillage_seed_confirm=true -e sillage_repo_id=DEPOT_LOCAL_APPROUVE
bash exams/exam-08/setup/prepare.sh NOUVEAU_DOSSIER
```

Prenez `exam08-sillage-broken` sur le parc. Remettez la fiche d’adresses de console et la copie candidat, qui comprend le rôle archivé et le script de lecture. Gardez le seed, la rubrique et les corrigés dans le checkout opérateur. Contrôlez que la politique web02 a une révision textuelle et que l’ancien chemin fstab est absent de la table des montages actifs.
