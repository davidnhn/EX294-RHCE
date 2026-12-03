# TP · Préparer la connexion des nœuds

## Distinguer connexion et élévation sur le nœud préparé

Après le bootstrap de `web01`, prédisez le nom renvoyé par `ssh -o BatchMode=yes -i ~/.ssh/ex294_automation automation@192.168.56.11 id -un` puis l’UID de `sudo -n id -u` dans la session. Comparez au résultat de `ansible web01 -m ansible.builtin.ping`. Si le premier test échoue, consultez la console avant de poursuivre.

## Amorçage sur les VM

1. Sur `control`, établissez la confiance SSH pour les trois adresses à partir des empreintes de console. Vérifiez le nom retourné avec `ssh labadmin@192.168.56.11 hostname`. Recommencez sur les autres nœuds.
2. Créez deux clés dédiées sur `control`, une d’opérateur et une de pratique. Choisissez des phrases de passe et chargez les clés dans un agent. Le laboratoire de base utilise le profil cryptographique par défaut de RHEL, avec Ed25519 disponible.

   ```bash
   ssh-keygen -t ed25519 -f ~/.ssh/ex294_operator -C ex294-operator
   ssh-keygen -t ed25519 -f ~/.ssh/ex294_automation -C ex294-automation
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/ex294_operator ~/.ssh/ex294_automation
   ssh-copy-id -i ~/.ssh/ex294_operator.pub labadmin@192.168.56.11
   ```

   Répétez `ssh-copy-id` pour `.12` et `.13`. Lorsque la connexion par mot de passe est interdite, posez la clé publique d’opérateur depuis la console sous le compte `labadmin`, avec le répertoire `~/.ssh` en `0700` et le fichier `authorized_keys` en `0600`. Laissez les paramètres SSH existants en place. Vérifiez la connexion de l’opérateur avec `ssh -o BatchMode=yes -i ~/.ssh/ex294_operator labadmin@192.168.56.11 id`.
3. Composez un premier play qui vérifie la VM, crée le groupe et le compte, fixe les attributs de `.ssh`, copie la clé publique et valide le fichier sudoers avec `visudo`. La [trame](starter/bootstrap.yml) et la [solution commentée](solution/bootstrap.yml) utilisent uniquement Core. Consultez `ansible-doc -s ansible.builtin.user` et `ansible-doc ansible.builtin.copy`.
4. Depuis la racine du dépôt, commencez sur `web01`. `--private-key` sélectionne la clé utilisée pour la connexion opérateur. La clé à distribuer vient d’une variable distincte. `-e ansible_user=labadmin` prend le pas sur la variable d’inventaire `automation`.

   ```bash
   ansible-playbook projects/03-ssh-bootstrap/solution/bootstrap.yml \
     --limit web01 -e ansible_user=labadmin --private-key ~/.ssh/ex294_operator \
     --ask-become-pass
   ```

   Rejouez immédiatement pour constater `changed=0`, puis répétez pour `web02` et `infra01`. La solution installe la clé de ce laboratoire comme seule clé du compte dédié `automation`. Prévoyez une gestion déclarative de plusieurs clés si ce compte doit être partagé.
5. Vérifiez ensuite la connexion sous `automation`, les permissions et l’élévation avec le [playbook de validation](tests/verify.yml). Comparez avec le [résultat attendu](expected-outputs/connection.txt).

   ```bash
   ssh -o BatchMode=yes -i ~/.ssh/ex294_automation automation@192.168.56.11 'id; sudo -n id -u'
   ansible managed --private-key ~/.ssh/ex294_automation -m ansible.builtin.ping
   ansible-playbook projects/03-ssh-bootstrap/tests/verify.yml --private-key ~/.ssh/ex294_automation
   ```

   Si le bootstrap utilise un chemin personnalisé, fournissez aussi `-e automation_public_key_path=CHEMIN_PUBLIC` au vérificateur.
   Pour les projets suivants, gardez la clé d’automatisation chargée via `ssh-add`. Une nouvelle session VS Code peut nécessiter un nouvel agent ou le rattachement au socket de l’agent existant.
