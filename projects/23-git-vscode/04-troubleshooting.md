# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le playbook est exécuté par le mauvais Python | Contrôler le terminal actif et ansible --version | Ouvrir le dev container ou activer le venv sur control |
| Le remote refuse le push | Examiner git remote -v et les noms de branches | Utiliser le remote bare prévu et définir le suivi |
| L’extension demande une image inexistante | Comparer le nom d’image local et la configuration devcontainer | Construire l’image dans le moteur configuré avant de rouvrir |
