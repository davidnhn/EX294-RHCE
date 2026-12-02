# Restauration du laboratoire

Conservez vos playbooks et notes dans un clone ou bundle situé hors des VM à restaurer. Arrêtez les VM concernées depuis leur console. Dans VirtualBox, sélectionnez chaque VM par son nom, ouvrez Snapshots et restaurez le point prévu. Un snapshot pris pendant une session de travail peut ramener les paquets et les clés à un état différent. Validez d’abord l’identité, le réseau et les disques par console, puis connectez-vous depuis `control`.

- `00-clean` restitue le laboratoire opérateur et permet de refaire le diagnostic et l’amorçage SSH.
- `03-ready` restitue l’accès Ansible et permet de rejouer le déploiement. Gardez `control` en l’état si votre clone et ses clés sont cohérents avec les nœuds restaurés.

Consignez le snapshot, l’heure, l’ID de boot et le résultat du contrôle. Si une empreinte a changé à la suite d’une réinstallation, vérifiez-la sur console avant de modifier `known_hosts`.
