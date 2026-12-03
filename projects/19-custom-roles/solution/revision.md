# Correction et révision

## Construction S

Créez `roles/mini_catalog/defaults/main.yml` avec `mini_catalog_profile: training`, `vars/main.yml` avec `mini_catalog_schema: 1` et `tasks/main.yml` avec une tâche `template`. Le [modèle local](../micro-labs/roles/mini_catalog/templates/catalog.json.j2) sérialise le profil. Le play appelle `include_role: {name: mini_catalog}`. Surchargez dans l’appel via `vars: {mini_catalog_profile: campus}` ou avec `-e mini_catalog_profile=campus`. Vérifiez le JSON via `python3 -m json.tool` et le mode avec `stat`. Le [rôle du TP sur VM](roles/ex294_service_catalog) ajoute une dépendance et un handler.

Le rôle écrit dans `{{ p19_micro_dir }}/catalog.json`. Un appelant qui réutilise le rôle doit fournir ce paramètre avant `include_role`. Créez le répertoire avec `mktemp -d` et importez le même garde que dans le [play local](../micro-labs/playbook.yml), avec `lab_local_dir: "{{ p19_micro_dir }}"`. Pour exécuter directement la correction du dépôt depuis sa racine :

```bash
work=$(mktemp -d)
ansible-playbook -i localhost, projects/19-custom-roles/micro-labs/playbook.yml \
  -e "p19_micro_dir=$work" -e p19_micro_profile=campus
python3 -m json.tool "$work/catalog.json"
```

Le résultat contient `"schema": 1` et `"profile": "campus"`. Gardez ce même dossier pour le rejeu. Le garde exige un dossier temporaire privé en `0700`, détenu par l’utilisateur courant et sans redirection par lien.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Lorsqu’une source plus prioritaire telle qu’un paramètre d’invocation fournit la même variable.
2. Dans la liste `dependencies` du fichier `meta/main.yml`.
3. Au chargement du play pour import_role, pendant l’exécution pour include_role.
4. Pour rendre une chaîne JSON correctement guillemetée, y compris si elle contient des caractères spéciaux.
5. Le profil rendu est configuré par l’appel. La présence de `httpd` dépend séparément du groupe web.

[Revenir à la fiche](../06-cheatsheet.md)
