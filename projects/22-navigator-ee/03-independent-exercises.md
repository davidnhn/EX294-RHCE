# Exercices autonomes

## S · Créer une sonde de runtime depuis un play vide

Écrivez un play local qui affiche la série de Core, son interpréteur et l’alias cible. Lancez-le avec Navigator natif. Donnez la configuration effectivement chargée et prouvez `localhost` et Core `2.16`. Si le moteur et l’image sont disponibles, refaites dans l’EE et comparez la provenance du Python et des collections.

1. Affichez la configuration effective avant d’interpréter le résultat du play.
2. Utilisez les variables intégrées du contrôleur et le nom choisi dans l’inventaire.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Distinguer contrôleur et image

Comparez la sortie de ansible --version à celle du play lancé en EE. Comparez les chemins de Python et le résultat de Navigator settings.

## E2 · Rechercher un autre module

Trouvez `ansible.posix.firewalld` et ses options dans l’image après coupure de la connexion externe. Comparez avec `podman run --rm localhost/ex294-ee:2.16.15 ansible-doc -s ansible.posix.firewalld`.

## E3 · Registre et disponibilité

Sauvegardez l’image localement, rechargez-la avant une séance hors ligne et comparez son ID. Si vous avez accès à un EE AAP 2.6, comparez le digest et les collections depuis le registre Red Hat.

Recherche hors ligne. Consultez `ansible-navigator run --help`, `ansible-navigator doc` et `podman image inspect`.
