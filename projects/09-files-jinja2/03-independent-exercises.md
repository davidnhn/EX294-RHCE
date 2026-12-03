# Exercices autonomes

[Déploiement D · Distribuer les noms de laboratoire depuis l’inventaire](07-deployment.md)

## S · Rendre et éditer deux fichiers avec des responsabilités distinctes

Dans un dossier temporaire, partez d’un play et d’un modèle vides. Rendez `actifs.txt` depuis deux objets dont un seul actif. Dans `options.conf` déjà initialisé avec une ligne opérateur, gérez une ligne de fonctionnalité et un bloc de deux propriétés. Prouvez le texte exact du catalogue, la conservation de la ligne opérateur, un seul bloc et `changed=0` au deuxième passage.

1. Écrivez d’abord le rendu voulu. Identifiez les lignes dont votre play est propriétaire.
2. Distinguez la génération complète de l’édition ciblée et contrôlez les octets avec une lecture externe.

[Correction séparée](solution/revision.md#construction-s)

## E1 · Conserver les propriétés opérateur

Ajoutez manuellement `custom=value` au fichier hérité. Rejouez vos tâches et prouvez la conservation des deux lignes opérateur.

## E2 · Rendre un inventaire dynamique

Ajoutez le nom d’équipe pour chaque web puis une section propre aux nœuds infrastructure. Vérifiez le rendu lorsque `web_team` manque en utilisant un filtre `default`.

## E3 · Comparer les contenus

Trouvez sur les VM les deux fichiers de travail et rapatriez le catalogue de chaque nœud. Comparez les sommes depuis la VM et le contrôleur.

Recherche hors ligne. Trouvez comment `regexp` et `backrefs` interagissent dans `lineinfile`. Comparez avec `replace` et ses options `before` et `after`.
