# Exercices autonomes

## E1 · Diagnostic ad hoc

Sur `web01`, utilisez `ansible-doc -s` pour identifier les options du module `stat`. Vérifiez la présence et les attributs de la page web après déploiement. Comparez avec un `stat` natif exécuté sur la VM. Expliquez le sens du chemin de destination dans un module distant.

## E2 · Titre personnalisé

En un seul passage, appliquez un titre personnalisé aux deux machines. Fournissez-le comme extra-var sous forme d’un objet JSON. Vérifiez avec le même extra-var et la validation indépendante. Relancez une fois sans extra-var et expliquez le changement observé.

## E3 · Contrôle par facts

Écrivez un play d’observation qui collecte seulement les facts de distribution et affiche la famille et la version majeure. Ajoutez une condition pour afficher un deuxième message uniquement sur EL10. Consultez le type de la valeur. Simulez une variante de condition avec une autre version et relevez le résultat `skipped`.

## E4 · Réparer une dérive circonscrite

Depuis la console de `web02`, arrêtez le service Apache déjà installé. Montrez que le test échoue sur `systemctl is-active`. Rejouez le déploiement et relevez quelle tâche annonce `changed`. Confirmez que le deuxième passage converge de nouveau.
