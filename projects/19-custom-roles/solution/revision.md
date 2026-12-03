# Correction et révision

## Construction S

Créez `roles/mini_catalog/defaults/main.yml` avec `mini_catalog_profile: training`, `vars/main.yml` avec `mini_catalog_schema: 1` et `tasks/main.yml` avec une tâche `template`. Le [modèle local](../micro-labs/roles/mini_catalog/templates/catalog.json.j2) sérialise le profil. Le play appelle `include_role: {name: mini_catalog}`. Surchargez dans l’appel via `vars: {mini_catalog_profile: campus}` ou avec `-e mini_catalog_profile=campus`. Vérifiez le JSON via `python3 -m json.tool` et le mode avec `stat`. Le [rôle du TP sur VM](roles/ex294_service_catalog) ajoute une dépendance et un handler.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Lorsqu’une source plus prioritaire telle qu’un paramètre d’invocation fournit la même variable.
2. Dans la liste `dependencies` du fichier `meta/main.yml`.
3. Au chargement du play pour import_role, pendant l’exécution pour include_role.
4. Pour rendre une chaîne JSON correctement guillemetée, y compris si elle contient des caractères spéciaux.
5. Le profil rendu est configuré par l’appel. La présence de `httpd` dépend séparément du groupe web.

[Revenir à la fiche](../06-cheatsheet.md)
