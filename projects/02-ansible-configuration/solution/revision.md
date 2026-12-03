# Correction et révision

## Construction S

Dans `inventory.yml`, les variables du groupe se partagent la connexion locale et la valeur initiale.

```yaml
---
all:
  children:
    lab:
      vars:
        ansible_connection: local
        team: ops
      hosts:
        alpha:
        beta:
          team: app
```

Vérifiez avec `ansible -i inventory.yml 'lab:!beta' --list-hosts`, `ansible-inventory -i inventory.yml --host beta` et `ansible -i inventory.yml lab -m ansible.builtin.ping`. Un avertissement sur la découverte de Python locale peut accompagner le `pong`.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le fichier effectivement chargé par cette exécution de Core.
2. L’alias est le nom dans l’inventaire et le play. `ansible_host` donne la destination de connexion.
3. `web01` dans l’inventaire de base.
4. La capacité à se connecter et exécuter un module Python sur la cible.
5. La fusion de plusieurs sources peut masquer un groupe manquant ou une variable différente.

[Revenir à la fiche](../06-cheatsheet.md)
