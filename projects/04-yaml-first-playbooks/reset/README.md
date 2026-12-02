# Reprendre le déploiement web

Conservez vos playbooks sur `control`. Restaurez uniquement `web01` et `web02` depuis `03-ready`. Contrôlez SSH et sudo avec `projects/03-ssh-bootstrap/tests/verify.yml --limit webservers` passé à `ansible-playbook`. Assurez-vous que la vérification web échoue avant rejeu, puis appliquez le playbook et contrôlez les deux VM.
