# Exercices autonomes

## S · Créer un rôle de catalogue depuis des fichiers vides

Créez un rôle dans un répertoire temporaire, avec une valeur par défaut et un schéma entier. Un play local l’appelle et produit un JSON en mode `0644`. Lisez `training` par défaut et `campus` avec surcharge, schéma `1` dans les deux cas. Un second passage sur la variante doit converger.

1. Placez le réglage de l’appelant et le contrat du document dans des dossiers différents.
2. Faites interpréter le JSON produit par un lecteur indépendant du template.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Valeurs de rôle

Changez une valeur dans defaults et dans vars puis fournissez votre valeur à l’invocation. Expliquez chaque valeur effective par la précédence des variables.

## E2 · Deux variantes

Invoquez le rôle pour deux groupes avec des paramètres différents et préservez leurs différences au second passage.

## E3 · Dépendance et fichiers

Supprimez dans votre branche la dépendance de préparation. Rejouez sur une VM propre, observez l’échec avant rendu puis rétablissez la déclaration.

Recherche hors ligne. Trouvez les mots-clés `roles`, `import_role` et `include_role`. Lisez les fichiers defaults, vars et meta du corrigé.
