# Exercices autonomes

## E1 · Version déterminée

À partir du dépôt de test, installez un couple VERSION-RELEASE avec `p11_package_version` et contrôlez-le via RPM. Partez d’un snapshot où ce paquet est absent.

## E2 · Transaction à plusieurs paquets

Ajoutez deux paquets et leurs dépendances au même dépôt. Utilisez une liste dans une invocation DNF et relevez le nombre de tâches comparé à une boucle.

## E3 · Échec de confiance

Avec un snapshot et une empreinte erronée, faites échouer l’import, puis restaurer l’empreinte attendue. Prouvez que `gpgcheck` reste actif.

Recherche hors ligne. Cherchez `enablerepo`, `disablerepo`, `fingerprint` et `update_cache` dans ansible-doc et comparez-les à dnf repoinfo.
