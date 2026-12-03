# Déploiement D · Distribuer les noms de laboratoire depuis l’inventaire

**Durée conseillée** — 35 min.

## Situation et prérequis

L’inventaire du projet 02 est la source des noms de travail. Écrivez un play et un modèle depuis deux fichiers vides. Entraînez-vous d’abord sur la copie locale où aucune résolution du système ne change.

## Entrées

Groupe `managed`, alias, propriété `ansible_host` et champ facultatif `p09_dns_name`. Trouvez un nom par défaut sous `.lab.ex294.test`. Omettez l’alias dont l’adresse est absente. La fixture utilise `192.0.2.21`, `192.0.2.23` et un alias sans adresse.

## Résultats à démontrer

Sur les VM préparées, gérez un bloc dans `/etc/hosts` sans supprimer les lignes de l’opérateur. Sur la copie locale, prouvez l’ordre, la conservation de localhost et l’absence de l’alias sans adresse. Refusez un nom répété avant l’écriture. Utilisez une requête NSS dans la source `files` et un rejeu à zéro changement.

## Documentation hors ligne

`ansible-doc ansible.builtin.template`, `ansible-doc ansible.builtin.blockinfile`, `man hosts` et `man getent`.

## Indices progressifs

- Parcourez des alias triés. Cherchez ensuite le dictionnaire de variables propre à chaque alias.
- Distinguez le rendu côté contrôleur de la méthode qui remplace uniquement la section gérée sur la cible.

[Correction séparée](solution/deployment.md)
