# TP · Boucles, conditions et tentatives

## Observer une attente qui finit par réussir

Après le micro-TP, lancez `ansible-playbook -i localhost, projects/06-loops-conditionals/micro-labs/transition.yml`. Prédisez le nombre de relances et le dernier `stdout`. Dans une copie du play, abaissez le seuil à `2` et adaptez la preuve. Le compteur est isolé et nettoyé par le play.

## Micro-TP local · Lire un résultat par élément

Le [playbook](micro-labs/playbook.yml) et son [inventaire](micro-labs/inventory.yml) utilisent deux alias en connexion locale. Les tâches ne modifient aucun fichier et n’emploient aucune élévation. Depuis la racine avec le venv actif, définissez `ANSIBLE_CONFIG="$PWD/ansible.cfg"` si vous travaillez sous WSL.

1. Prédisez la liste produite par `dict2items` et, pour chaque alias, la valeur du `when` sur `frontend`. Exécutez le play.

   ```bash
   p=projects/06-loops-conditionals/micro-labs
   ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" --list-hosts
   ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml"
   ```

2. Comparez `Lire les résultats individuels` sur les deux hôtes. Retrouvez l’objet `frontend` avec `stdout: frontend` sur `micro-web01`, puis avec `skipped: true` et `stdout` absent sur `micro-infra01`. Relisez `applied_stdout` et `names`. Pourquoi y a-t-il trois objets dans `results` pour seulement deux noms sur l’alias infrastructure ?
3. Repérez le `stat` qui trouve le fichier `inventory.yml`. Rejouez avec un chemin garanti absent dans un répertoire temporaire. Relevez les deux messages de relance et le code retour non nul avant de retirer le répertoire.

   ```bash
   probe_dir=$(mktemp -d)
   if ansible-playbook -i "$p/inventory.yml" "$p/playbook.yml" \
       --limit micro-web01 -e "p06_micro_probe=$probe_dir/missing"; then
     echo "Succès inattendu"
   else
     echo "Code retour du playbook : $?"
   fi
   rmdir -- "$probe_dir"
   ```

4. Comparez `stat.exists` et `changed` dans l’échec final. La condition d’attente échoue sur une observation obtenue et `false` signifie ici que le fichier est absent.

L’[exercice A](03-independent-exercises.md) réutilise le résultat de la boucle pour prouver quels éléments ont été exécutés. Le TP suivant crée des marqueurs persistants sur les VM préparées.

## TP sur VM · Marqueurs et vérification de leur contenu

Depuis la racine du dépôt sur le contrôleur, préparez le dictionnaire des vérifications et les groupes du laboratoire. Travaillez avec la trame dans une branche d’exercice.

1. Déclarez les contrôles `os` et `network` pour tous et `frontend` pour les serveurs web.
2. Rendez un fichier `.ready` par contrôle, utilisez `loop_var` et imprimez le nom de l’élément. Examinez le résultat `results` sur `infra01`.
3. Attendez le marqueur réseau avec `stat`. Avec les valeurs de la solution, trois relances sont possibles après la première observation. Reproduisez le délai en pointant `p06_probe` vers un fichier manquant.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/06-loops-conditionals/solution/site.yml
ansible-playbook projects/06-loops-conditionals/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
