# Galaxy, collections et rôles système RHEL

Un FQCN désigne le namespace, la collection et le contenu. Galaxy peut installer à partir d’un artefact local. Inspectez `MANIFEST.json`, `meta/runtime.yml` et `requires_ansible` avant de choisir une version. Un rôle autonome se distribue séparément. La collection rassemble des rôles et des modules sous le même espace de noms.

Sous RHEL, `rhel-system-roles` installe le contenu `redhat.rhel_system_roles`. Lisez la documentation fournie par le RPM et relevez son NVR. Le rôle `timesync` débute un scénario distinct parce qu’il peut changer la liste de sources. Le laboratoire de base fonctionne aussi avec la collection d’exercice créée ici.

[RHEL System Roles](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/automating_system_administration_by_using_rhel_system_roles/index)
