# Correction · Paramétrer un projet Navigator vierge

Créez un dossier temporaire avec le venv du parcours actif. Placez les deux fichiers suivants dans ce dossier.

```ini
[defaults]
inventory = inventory.ini
host_key_checking = True
retry_files_enabled = False
```

```yaml
---
ansible-navigator:
  mode: stdout
  execution-environment:
    enabled: false
    image: localhost/ex294-ee:2.16.15
    pull:
      policy: never
  playbook-artifact:
    enable: true
    save-as: runtime-artifact-local.json
```

Enregistrez-les comme `ansible.cfg` et `ansible-navigator.yml`. Créez `inventory.ini` avec la ligne `localhost ansible_connection=local` et `site.yml` à partir de la [sonde](site.yml). Les sections Navigator sélectionnent l’interface et la politique d’image. `ANSIBLE_HOST_KEY_CHECKING` prend la priorité sur la valeur par défaut potentiellement injectée par Runner.

```bash
export ANSIBLE_CONFIG="$PWD/ansible.cfg"
export ANSIBLE_NAVIGATOR_CONFIG="$PWD/ansible-navigator.yml"
export ANSIBLE_HOST_KEY_CHECKING=True
ansible-navigator settings --effective -m stdout
ansible-navigator config -m stdout dump --only-changed
ansible-navigator run site.yml -m stdout
ansible-navigator replay runtime-artifact-local.json -m stdout
ansible-navigator run site.yml -m interactive --pae false
```

Attendez `localhost` dans le résultat, `Core 2.16.15` et un chemin vers le venv pour le mode natif. Core utilise l’inventaire déclaré dans la configuration. Pour le diagnostic d’inventaire, passez `-i localhost, --list-hosts` au play distant de la correction et expliquez le résultat `hosts (0)`. Pour la comparaison en EE, le [guide](../07-runtimes.md) fournit le nom de l’image, la configuration et le contrôle des montages.
