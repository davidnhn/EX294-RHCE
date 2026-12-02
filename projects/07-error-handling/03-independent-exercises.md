# Exercices autonomes

## E1 · Échec attendu

Provoquez le rejet de la fixture puis relevez le nom de tâche et le champ `msg`. Prouvez que le JSON de secours est valide.

## E2 · Interpréter les codes

Lancez `test -e` sur un marqueur absent et présent. Écrivez un `failed_when` qui admet 0 et 1. Activez le diagnostic isolé avec `p07_show_ignored=true` et relevez le compteur `ignored`.

## E3 · Refuser une panne non prévue

Depuis une branche, retirez le fichier source valide du scénario normal. Expliquez pourquoi une copie en échec ne doit pas produire un succès et pourquoi le contrôle final reste pertinent.

Recherche hors ligne. Trouvez les options `validate`, `force` et `backup` de `copy`, puis la structure de `assert` et `fail`.
