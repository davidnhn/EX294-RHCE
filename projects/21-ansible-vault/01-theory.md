# Ansible Vault et protection des traces

**Prérequis** — variables et fichiers des projets 05 et 09, fixture synthétique et dossier privé hors dépôt.

**Objectifs** — charger et utiliser une valeur protégée, vérifier le mode sans fuite et montrer l’effet d’un rekey.

- **HIGH** — fichier Vault, variable chiffrée et protection des résultats.
- **MEDIUM** — rekey, identités et permissions à destination.
- **LOW** — comparaison confidentielle par empreinte.

## Suivre la valeur à travers quatre états

`ansible-vault create` chiffre l’ensemble du fichier YAML. `encrypt_string` produit un bloc `!vault` pour une seule valeur, avec les autres champs lisibles. Dans les deux cas, le contrôleur déchiffre à l’usage de la variable. Une identité `train@prompt` associe un libellé et une source de mot de passe. Le lab charge `include_vars` dans un dictionnaire et transmet le texte au module qui l’écrit pour le consommateur. `no_log` masque le résultat de la tâche et `diff: false` supprime le contenu du diff. `mode: '0600'` règle les droits du fichier consommé. Protégez aussi la valeur dans les tâches suivantes, les paramètres d’appel et la sortie du vérificateur.

`rekey` modifie le chiffrement du fichier. Le contenu déchiffré et la destination peuvent rester identiques. Changer la valeur applicative avec `edit` puis déployer change en revanche ce que lit le consommateur. Pour le vérifier, `secret ~ '\n'` crée la chaîne exacte écrite. `hash('sha256')` calcule son empreinte en chaîne hexadécimale. Le contrôle compare cette chaîne au résultat du module `stat` sans les afficher.

Vault chiffre un fichier YAML ou une valeur. Un Vault ID comme `train@prompt` associe une identité à une source de mot de passe. Le résultat est déchiffré lorsqu’Ansible en a besoin. Le secret peut être exposé par debug, par le diff ou par le fichier lu en production. Protégez ces surfaces avec `no_log`, `diff: false` et les permissions du consommateur.

La rotation du mot de passe du Vault et celle de la valeur du service sont distinctes. `rekey` change le chiffrement du fichier. Modifiez la valeur avec `edit` et redéployez pour faire évoluer le secret utilisé.

[Vault dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/vault_guide/index.html)
