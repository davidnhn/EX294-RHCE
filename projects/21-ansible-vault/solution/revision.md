# Correction et révision

## Construction S

Dans le play local, chargez `exercise.yml` par `include_vars: {file: exercise.yml, name: donnees}` avec `no_log: true`. Copiez `{{ donnees.sample }}\n` dans un fichier du dossier temporaire avec `mode: '0600'`, `no_log: true` et `diff: false`. Un `stat` avec `checksum_algorithm: sha256` et une assertion protégée vérifient le mode et l’empreinte du contenu exact. Relevez les tâches masquées dans le journal. Le [play local](../micro-labs/playbook.yml) montre ce contrôle. Réutilisez le fichier chiffré après `ansible-vault rekey --vault-id train@prompt --new-vault-id next@prompt exercise.yml` en passant `--vault-id next@prompt` au play.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Le premier masque le document complet, le second laisse le YAML et les autres clés lisibles.
2. Sur le contrôleur lorsqu’il charge la donnée pour la tâche.
3. Le résultat de la tâche concernée. Les usages suivants de la valeur demandent leurs propres protections.
4. Le texte déchiffré reste identique, donc le fichier cible satisfait la même demande.
5. Le contrôle doit comparer les octets écrits, y compris le saut final.

[Revenir à la fiche](../06-cheatsheet.md)
