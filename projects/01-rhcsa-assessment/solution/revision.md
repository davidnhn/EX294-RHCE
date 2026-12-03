# Correction et révision

## Construction S

Sauvegardez ce script de lecture. La redirection conserve le compteur dans le shell de la boucle.

```bash
#!/usr/bin/env bash
if [[ $# != 1 || ! -f $1 || ! -r $1 ]]; then
    printf '%s\n' 'Fichier lisible requis' >&2
    exit 2
fi
count=0
while read -r name status; do
    if [[ -n $name && $status == active ]]; then
        printf '%s\n' "$name"
        count=$((count + 1))
    fi
done < "$1"
printf 'count=%d\n' "$count"
```

Vérifiez avec `bash -n`, deux fichiers terminés par un saut de ligne et un appel sans argument. La [solution du TP](report.sh) normalise en plus les fins de ligne CRLF.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Il cherche une sous-chaîne. Comparez la deuxième colonne exactement.
2. Immédiatement après la commande mesurée.
3. Lire `is-active` et `is-enabled`, puis vérifier l’activité après un reboot si la station le demande.
4. Une boucle exécutée dans un sous-shell perd ses modifications lorsqu’on revient au shell parent.
5. Aucune ligne sélectionnée. Une erreur de lecture est une autre situation.

[Revenir à la fiche](../06-cheatsheet.md)
