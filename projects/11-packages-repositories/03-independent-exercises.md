# Exercices autonomes

[Déploiement D · Installer un profil de paquets depuis un dépôt signé](07-deployment.md)

## S · Construire un contrôle de paquet et de dépôt

Écrivez un play d’observation vide pour `infra01` après le TP. Vérifiez que le RPM `tree` est installé et que le fichier du dépôt déclare `baseurl=file:///var/tmp/ex294-11-repo` et `gpgcheck=1`. Prouvez le NVR et la présence des deux propriétés dans la section du dépôt, puis rejouez à `changed=0`.

1. Séparez l’état RPM de la configuration de la source.
2. Lisez la section du fichier `.repo` qui correspond à l’identifiant du TP.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Version déterminée

À partir du dépôt de test, installez un couple VERSION-RELEASE avec `p11_package_version` et contrôlez-le via RPM. Partez d’un snapshot où ce paquet est absent.

## E2 · Transaction à plusieurs paquets

Ajoutez deux paquets et leurs dépendances au même dépôt. Utilisez une liste dans une invocation DNF et relevez le nombre de tâches comparé à une boucle.

## E3 · Échec de confiance

Avec un snapshot et une empreinte erronée, faites échouer l’import, puis restaurer l’empreinte attendue. Prouvez que `gpgcheck` reste actif.

Recherche hors ligne. Cherchez `enablerepo`, `disablerepo`, `fingerprint` et `update_cache` dans ansible-doc et comparez-les à dnf repoinfo.
