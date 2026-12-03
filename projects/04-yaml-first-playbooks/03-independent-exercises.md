# Exercices autonomes

## S · Créer et vérifier un fichier depuis un play vide

Dans un répertoire temporaire, créez un playbook local sans élévation. Obtenez `fiche.txt` en mode `0644` avec les lignes `Formation` puis `prêt`, chacune terminée par un saut. Prouvez le contenu et le mode par une lecture indépendante et zéro changement au rejeu.

1. Définissez la cible et la connexion avant la destination.
2. Cherchez un module qui accepte du contenu et un mode dans la même tâche.

[Correction séparée](solution/revision.md#construction-s)

Travaillez à partir du micro-TP pour A et du laboratoire `03-ready` pour E1 à E4. Notez votre prédiction et la preuve obtenue avant de consulter les [corrections séparées](solution/exercices.md).

## A · Rétablir les permissions

Entre les deux copies du [micro-TP](micro-labs/playbook.yml), changez le mode du fichier temporaire en `0600` sans toucher au contenu. Faites rétablir `0644` par la deuxième copie. Ajoutez une troisième application pour démontrer la convergence. Votre preuve doit inclure les modes lus avant et après correction, les deux derniers drapeaux `changed` et le contenu initial préservé.

1. Cherchez comment `file` modifie les attributs d’un fichier existant et comment `stat` renvoie le mode.
2. Utilisez le chemin temporaire déjà enregistré et deux lectures `stat`. Modifiez l’assertion du micro-TP pour distinguer la réparation de la troisième application.

## E1 · Diagnostic ad hoc

Sur `web01`, utilisez `ansible-doc -s` pour identifier les options du module `stat`. Vérifiez la présence et les attributs de la page web après déploiement. Comparez avec un `stat` natif exécuté sur la VM. Expliquez le sens du chemin de destination dans un module distant.

1. Recherchez le paramètre `path` et la section `RETURN VALUES`.
2. Comparez `exists`, `uid`, `gid` et `mode` à une lecture native sur la cible.

## E2 · Titre personnalisé

En un seul passage, appliquez un titre personnalisé aux deux machines. Fournissez-le comme extra-var sous forme d’un objet JSON. Vérifiez avec le même extra-var et la validation indépendante. Relancez une fois sans extra-var et expliquez le changement observé.

1. Identifiez la clé de la variable dans la trame et dans le test. Choisissez un titre contenant `&`.
2. Contrôlez séparément la chaîne d’entrée et le texte du `h1` dans la réponse HTTP. Gardez le même JSON pour les deux playbooks.

## E3 · Contrôle par facts

Écrivez un play d’observation qui demande seulement les clés de facts de famille et de version majeure. Affichez les valeurs et le type de la version. Ajoutez une condition pour afficher un deuxième message uniquement sur EL10. Essayez la même condition avec une autre version et relevez le résultat `skipped`.

1. Désactivez la collecte automatique pour choisir les clés exportées avec `setup.filter`.
2. Appliquez `type_debug` à la version et comparez la condition avec un littéral du même type.

## E4 · Réparer une dérive circonscrite

Depuis la console de `web02`, arrêtez le service Apache déjà installé. Montrez que le test échoue sur `systemctl is-active`. Rejouez le déploiement et relevez quelle tâche annonce `changed`. Confirmez que le deuxième passage converge de nouveau.

1. Limitez les tests et le rejeu à `web02` avec la même valeur de titre qu’au déploiement précédent.
2. Relevez l’activité et l’activation au boot. Une action `stop` modifie seulement l’activité courante.
