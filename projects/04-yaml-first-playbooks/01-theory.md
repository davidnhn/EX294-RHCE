# D’une commande à un playbook

Une commande ad hoc appelle un module pour un pattern d’hôtes. Elle sert à examiner un état ou à réaliser une action ponctuelle. Un playbook enregistre l’ordre et la cible, déclare les paramètres et permet le rejeu. Sa racine est une liste de plays. Sous un play, `tasks` introduit une liste de tâches. Sous une tâche, les options du module forment un dictionnaire indenté d’un niveau.

Ansible applique la structure YAML, puis évalue les expressions Jinja2 à leur point d’usage. Le bloc `content: |` conserve les retours à la ligne du texte. Une chaîne qui commence par `{{` doit être entourée de guillemets pour YAML. Sous `when` et dans les assertions, écrivez directement les expressions booléennes.

`dnf` avec `state: present` conserve un paquet déjà installé. `service` avec `state: started` demande un service actif et `enabled: true` conserve la cible de démarrage. `copy` compare le contenu et les attributs avant d’écrire. Répéter volontairement `state: restarted` à chaque passage donnerait des changements alors que le service est déjà actif.

| État | Indication |
| --- | --- |
| `ok` | La tâche a réussi sans changement indiqué |
| `changed` | Le module rapporte une transition ou une commande signale un changement selon ses règles |
| `failed` | Une erreur du module ou une condition d’échec a arrêté la tâche |
| `skipped` | Une condition ou une option de vérification a écarté la tâche |
| `unreachable` | Ansible n’a pas pu établir ou maintenir la connexion requise |
