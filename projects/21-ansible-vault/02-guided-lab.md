# TP · Ansible Vault et protection des traces

## Faire tourner le consommateur après un rekey

Créez `work=$(mktemp -d)`. Lancez `ansible-vault create --vault-id train@prompt "$work/exercise.yml"` et saisissez une clé `sample` avec une valeur synthétique. Lancez `ansible-playbook -i localhost, projects/21-ansible-vault/micro-labs/playbook.yml -e "p21_micro_dir=$work" --vault-id train@prompt --diff`. Faites un `rekey` du fichier d’exercice avec une nouvelle identité et réexécutez le play avec celle-ci. Attendez la même empreinte (sans affichage), le mode `0600` et `changed=0`.

## Vault sur la VM préparée

Depuis la racine du dépôt sur le contrôleur, préparez `.lab/21` avec des permissions privées et un fichier Vault créé localement. Travaillez avec la trame dans une branche d’exercice.

1. Créez le dossier `install -d -m 0700 .lab/21`. Lancez `ansible-vault create --vault-id train@prompt .lab/21/secret.yml` et entrez dans l’éditeur une clé YAML `p21_secret` contenant une valeur synthétique d’au moins 20 caractères. Ne passez cette valeur ni mot de passe sur la ligne de commande.
2. Contrôlez l’en-tête du fichier avec `head -n 1`. Chargez la valeur dans la solution avec une identité Vault et vérifiez les permissions de la destination.
3. Relancez la solution avec `--diff` et comparez la sortie. Effectuez une rotation du mot de passe de Vault avec `ansible-vault rekey --vault-id train@prompt --new-vault-id next@prompt .lab/21/secret.yml` puis vérifiez que le contenu déployé reste identique.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/21-ansible-vault/solution/site.yml --vault-id train@prompt
ansible-playbook projects/21-ansible-vault/tests/verify.yml --vault-id train@prompt
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
