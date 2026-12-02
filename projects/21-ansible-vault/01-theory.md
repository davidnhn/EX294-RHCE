# Ansible Vault et protection des traces

Vault chiffre un fichier YAML ou une valeur. Un Vault ID comme `train@prompt` associe une identité à une source de mot de passe. Le résultat est déchiffré lorsqu’Ansible en a besoin. Le secret peut être exposé par debug, par le diff ou par le fichier lu en production. Protégez ces surfaces avec `no_log`, `diff: false` et les permissions du consommateur.

La rotation du mot de passe du Vault et celle de la valeur du service sont distinctes. `rekey` change le chiffrement du fichier. Modifiez la valeur avec `edit` et redéployez pour faire évoluer le secret utilisé.

[Vault dans Core 2.16](https://docs.ansible.com/projects/ansible-core/2.16/vault_guide/index.html)
