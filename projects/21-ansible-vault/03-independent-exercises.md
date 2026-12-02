# Exercices autonomes

## E1 · Chiffrer une valeur

Utilisez `ansible-vault encrypt_string --vault-id train@prompt --stdin-name p21_secret` pour une valeur synthétique saisie sur stdin. Remplacez le fichier de test par le YAML obtenu et rejouez.

## E2 · Gérer le cycle de vie

Sur une copie de données synthétiques, comparez `view`, `edit`, `encrypt` et `decrypt`. Gardez le déchiffrement temporaire uniquement sous .lab/21 et rechiffrez dès la vérification.

## E3 · Observer les risques dans les résultats

Utilisez une chaîne jetable connue et capturez un passage avec `--diff` dans .lab/21. Recherchez la chaîne sans l’ajouter à l’historique de commandes et vérifiez que les permissions sur la cible restent 0600.

Recherche hors ligne. Consultez `ansible-vault --help`, `ansible-vault rekey --help` et `ansible-doc -t keyword no_log`.
