# Exercices autonomes

## S · Construire un dossier de preuve du laboratoire

À partir d’une fiche vide, relevez les quatre alias, leur adresse privée, le chemin par défaut et le nom du snapshot préparé. Pour chaque cible gérée, vérifiez l’identité de console et la destination jointe depuis `control`. Pour `infra01`, annotez seulement les disques présents, système et exercice. L’acceptation exige quatre identités et trois chemins SSH privés cohérents.

1. Séparez ce que voit la console de ce que voit le contrôleur.
2. Identifiez chaque interface par sa MAC et recoupez les disques avec leurs identifiants stables.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Contrôler le chemin réseau

Sur `control`, identifiez les interfaces utilisées vers un hôte privé et vers un hôte de dépôt. Consignez `ip route get 192.168.56.13` et `ip route`. Expliquez le rôle de `ipv4.never-default` et démontrez que la session SSH privée reste accessible après désactivation du NAT sur la seule VM `web01`.

## E2 · Distinguer les disques

Depuis la console de `infra01`, retrouvez le support de `/` et les deux disques secondaires à l’aide de `findmnt`, `lsblk` et `ls -l /dev/disk/by-id`. Reliez chaque disque secondaire à un port SATA ou à un identifiant unique. Décrivez leur état initial sans écrire sur les supports.

## E3 · Restaurer une VM

Créez un fichier témoin dans le dossier personnel de `labadmin` sur `web02`. Restaurez le snapshot `00-clean` de cette VM. Vérifiez l’absence du témoin et relancez le contrôle de VM. Retrouvez un paramètre de `nmcli` dans le manuel avant de reprendre le parcours.
