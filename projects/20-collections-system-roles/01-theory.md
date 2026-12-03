# Galaxy, collections et rôles système RHEL

**Prérequis** — projet 19 et venv avec les versions du parcours. RPM RHEL pour le volet temps.

**Objectifs** — construire, installer et invoquer une collection locale en isolant son chemin, puis distinguer version livrée et résultat d’exécution.

- **HIGH** — Galaxy, version, rôle et FQCN.
- **MEDIUM** — inspection du contenu et rôle système.
- **LOW** — distribution d’un plugin dans une collection.

## Identifier l’objet dont on a besoin

Un module applique ou observe une ressource. Un plugin étend un mécanisme comme le filtre Jinja ou la connexion. Un rôle rassemble tâches, paramètres et fichiers autour d’un objectif. Une collection peut distribuer ces contenus sous un namespace. Dans `community.general.ini_file`, `community.general` est la collection et `ini_file` le module. Dans `labops.training.notice`, `notice` est un rôle. Le préfixe désigne sa provenance et l’action qui l’appelle détermine le type attendu.

`ansible-galaxy collection build` lit `galaxy.yml` et produit l’artefact avec sa version. `install` met l’artefact à disposition du runtime sur le contrôleur. `ansible-galaxy collection list` confirme le nom, le chemin et la version. Le rôle s’exécute ensuite via `include_role` et sa tâche `copy` agit sur la cible. Dans la variante RHEL, `timesync_ntp_servers` est une liste de dictionnaires. `hostname` vient de la chaîne d’entrée et `iburst: true` est un booléen. Vérifiez `chronyc sources -v` sur la VM après application.

Un FQCN désigne le namespace, la collection et le contenu. Galaxy peut installer à partir d’un artefact local. Inspectez `MANIFEST.json`, `meta/runtime.yml` et `requires_ansible` avant de choisir une version. Un rôle autonome se distribue séparément. La collection rassemble des rôles et des modules sous le même espace de noms.

Sous RHEL, `rhel-system-roles` installe le contenu `redhat.rhel_system_roles`. Lisez la documentation fournie par le RPM et relevez son NVR. Le rôle `timesync` débute un scénario distinct parce qu’il peut changer la liste de sources. Le laboratoire de base fonctionne aussi avec la collection d’exercice créée ici.

[RHEL System Roles](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/automating_system_administration_by_using_rhel_system_roles/index)
