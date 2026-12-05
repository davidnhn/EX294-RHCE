# Déploiement D · Installer un profil de paquets depuis un dépôt signé

**Durée conseillée** — 40 min après préparation du dépôt.

## Situation et prérequis

Sur le snapshot `03-ready`, les web ont besoin de jq et l’infrastructure de lsof. Tout le parc doit recevoir la même version approuvée de tree. Commencez par un play vide et le garde du laboratoire.

## Entrées

Dépôt `.lab/rpmrepo/` avec `tree`, `jq`, `lsof`, leurs dépendances, `repodata` signé, `key.asc` et `repo-key.asc`. Relevez l’empreinte du signataire des RPM, le SHA-256 de `repo-key.asc` et le NVR de `tree` via `rpm -qp`. Préparez aussi un nom de paquet inexistant et un chemin de dépôt vide pour le diagnostic.

## Résultats à démontrer

Sur les web, prouvez l’installation de jq. Sur infra01, prouvez l’installation de lsof. Sur les trois, contrôlez la version de tree, l’URL, les clés, `gpgcheck` et `repo_gpgcheck`. Montrez que le rejeu ne demande pas de transaction. Distinguez un paquet absent d’une source inaccessible par le diagnostic DNF.

## Documentation hors ligne

`ansible-doc ansible.builtin.dnf ansible.builtin.yum_repository ansible.builtin.rpm_key`, `man dnf`, `man rpm` et `man rpmkeys`.

## Indices progressifs

- Choisissez le profil avant la transaction et donnez au gestionnaire une seule liste.
- Mesurez séparément le contenu de la configuration du dépôt et le résultat dans la base RPM.

[Correction séparée](solution/deployment.md)
