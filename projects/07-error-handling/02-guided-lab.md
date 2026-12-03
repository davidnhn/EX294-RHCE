# TP · Gestion des erreurs et reprise

## Tester le chemin normal puis la récupération

Exécutez `ansible-playbook -i localhost, projects/07-error-handling/micro-labs/playbook.yml`, puis la même commande avec `-e '{"p07_micro_invalid":true}'`. Prédisez le code de `test`, la branche parcourue et le profil final dans chaque passe. Le dossier temporaire disparaît même après une validation échouée. Comparez au scénario sur VM ci-dessous.

## TP sur VM

Depuis la racine du dépôt sur le contrôleur, préparez un fichier normal et la fixture JSON invalide. Travaillez avec la trame dans une branche d’exercice.

1. Créez un répertoire d’exercice et un JSON normal avec `profile` à `normal`. Vérifiez-le avec `python3 -m json.tool`.
2. Dans un bloc, développez une copie avec `validate` puis un secours qui publie `profile: recovery`. Contrôlez séparément la configuration finale.
3. Rejouez sur web01 avec `-e '{"p07_simulate_invalid":true}'` pour provoquer la récupération prévue. Passez la même variable au contrôle.

Comparez votre travail à la [solution](solution/site.yml). Appliquez-la puis lancez le contrôle séparé.

```bash
ansible-playbook projects/07-error-handling/solution/site.yml
ansible-playbook projects/07-error-handling/tests/verify.yml
```

Comparez au [résultat attendu](expected-outputs/state.txt) puis rejouez le déploiement. Examinez le récapitulatif et expliquez les changements restants.
