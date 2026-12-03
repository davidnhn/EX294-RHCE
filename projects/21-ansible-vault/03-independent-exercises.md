# Exercices autonomes

## S · Écrire un consommateur de données Vault depuis un play vide

Travaillez dans un dossier temporaire fermé. Chiffrez un YAML contenant une donnée synthétique. Sur localhost sans élévation, créez un fichier consommé en mode `0600` et prouvez l’identité du texte sans l’imprimer. La trace en `--diff` doit rester exempte de la valeur. Exigez `changed=0` après une rotation du mot de passe du Vault.

1. Tracez la source YAML, le résultat de la tâche et le texte du consommateur comme trois surfaces séparées.
2. Comparez des propriétés lisibles et une empreinte calculée à partir des octets exacts.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Chiffrer une valeur

Utilisez `ansible-vault encrypt_string --vault-id train@prompt --stdin-name p21_secret` pour une valeur synthétique saisie sur stdin. Remplacez le fichier de test par le YAML obtenu et rejouez.

## E2 · Gérer le cycle de vie

Sur une copie de données synthétiques, comparez `view`, `edit`, `encrypt` et `decrypt`. Gardez le déchiffrement temporaire uniquement sous .lab/21 et rechiffrez dès la vérification.

## E3 · Observer les risques dans les résultats

Utilisez une chaîne jetable connue et capturez un passage avec `--diff` dans .lab/21. Recherchez la chaîne sans l’ajouter à l’historique de commandes et vérifiez que les permissions sur la cible restent 0600.

Recherche hors ligne. Consultez `ansible-vault --help`, `ansible-vault rekey --help` et `ansible-doc -t keyword no_log`.
