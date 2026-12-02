# Exercices autonomes

## E1 · Distinguer contrôleur et image

Comparez la sortie de ansible --version à celle du play lancé en EE. Comparez les chemins de Python et le résultat de Navigator settings.

## E2 · Rechercher un autre module

Trouvez `ansible.posix.firewalld` et ses options dans l’image après coupure de la connexion externe. Comparez avec `podman run --rm localhost/ex294-ee:2.16.15 ansible-doc -s ansible.posix.firewalld`.

## E3 · Registre et disponibilité

Sauvegardez l’image localement, rechargez-la avant une séance hors ligne et comparez son ID. Si vous avez accès à un EE AAP 2.6, comparez le digest et les collections depuis le registre Red Hat.

Recherche hors ligne. Consultez `ansible-navigator run --help`, `ansible-navigator doc` et `podman image inspect`.
