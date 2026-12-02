# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| La page par défaut apparaît | Vérifier Host et la sortie Apache -S | Choisir le nom configuré dans ServerName |
| L’ancienne unité est exécutée | Comparer le fichier rendu et la définition connue par systemd | Utiliser daemon_reload et rejouer le test |
| Le vhost ne se recharge pas | Vérifier httpd -t et journalctl -u httpd | Corriger la syntaxe ou l’accès au DocumentRoot |
